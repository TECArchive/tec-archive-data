#!/usr/bin/env python3
"""
Export TEC onchain activity (token transfers + contract event logs) for Gnosis and
Optimism into raw/onchain/.

Per-chain explorer (both return Etherscan-compatible {status, message, result}):
  - Gnosis   -> Etherscan V2 API (needs free ETHERSCAN_API_KEY; https://etherscan.io/myapikey).
               Gnosis (chainid 100) IS on the free tier. Block-range pagination.
  - Optimism -> Blockscout (https://optimism.blockscout.com/api). FREE, no key.
               (Etherscan's free tier excludes Optimism.) Page-based pagination.

A single failing endpoint is logged and skipped; it never aborts the whole run.

Usage:
  ETHERSCAN_API_KEY=... python export_onchain.py --sleep 0.25      # both chains
  python export_onchain.py --chains optimism --sleep 0.5          # Optimism only (no key)
"""
from __future__ import annotations
import argparse
import json
import os
import sys
import time
import urllib.request
import urllib.error

EXPLORERS = {
    "gnosis": {"kind": "etherscan", "base": "https://api.etherscan.io/v2/api",
               "chainid": 100, "paginate": "block"},
    "optimism": {"kind": "blockscout", "base": "https://optimism.blockscout.com/api",
                 "paginate": "page"},
}

# Mirror of meta/ONCHAIN_ADDRESSES.md (label -> address)
ADDRESSES = {
    "gnosis": {
        "TEC_token": "0x5dF8339c5E282ee48c0c7cE8A7d01a73D38B3B27",
        "AugmentedBondingCurve": "0x74ade20c12067e2f9457c037809a73f35694f99f",
        "BondingCurveReserve": "0x4a3C145c35Fa0daa58Cb5BD93CE905B086087246",
        "CommonPool": "0x01d9c9Ca040e90fEB47c7513d9A3574f6e1317bD",
        "TokenManager": "0x080C696B7bD6d830BF5092Fe7DFcb72B42BdD8b7",
        "GardensDAO": "0x1fc7e8d8e4bbbef77a4d035aec189373b52125a8",
    },
    "optimism": {
        "TEC_token": "0x8fc7c1109c08904160d6ae36482b79814d45eb78",
        "RedemptionClaim_dapp": "0x55456B5a78b1EA17771caf0f99C7fEd7292670A5",
        "TECClaim": "0x873f0EFeA1a72B2a5ff6ef755fF5Cbf80A324D43",
    },
}
TOKENS = {"TEC_token"}


def _blk(v):
    if v is None or v == "":
        return 0
    if isinstance(v, str):
        s = v.strip()
        return int(s[2:] or "0", 16) if s.lower().startswith("0x") else (int(s) if s else 0)
    return int(v)


def call(explorer, params, key, sleep, attempt=0):
    """Return parsed JSON; on a persistent transport error return an error dict
    (never raise) so one bad endpoint doesn't abort the run."""
    p = dict(params)
    if explorer["kind"] == "etherscan":
        p["chainid"] = explorer["chainid"]
        p["apikey"] = key
    else:
        bs_key = os.environ.get("BLOCKSCOUT_API_KEY")
        if bs_key:
            p["apikey"] = bs_key
    qs = "&".join(f"{k}={v}" for k, v in p.items())
    req = urllib.request.Request(f"{explorer['base']}?{qs}", headers={"User-Agent": "tec-archive/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        time.sleep(sleep)
        return data
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as e:
        if attempt < 3:
            time.sleep(1.5 * (attempt + 1))
            return call(explorer, params, key, sleep, attempt + 1)
        return {"status": "0", "message": "TransportError", "result": str(e)}


def _collect(result, seen, out):
    added = 0
    for r in result:
        rid = (r.get("hash") or r.get("transactionHash", ""), str(r.get("logIndex", "")),
               r.get("from", ""), r.get("to", ""), str(r.get("value", "")))
        if rid in seen:
            continue
        seen.add(rid)
        out.append(r)
        added += 1
    return added


def fetch_paged(explorer, base_params, key, sleep, offset):
    """Page-based (Blockscout) or block-range (Etherscan) pagination. Logs and stops
    on an API error rather than raising."""
    out, seen = [], set()
    mode = explorer.get("paginate", "block")
    if mode == "page":
        page = 1
        while page <= 10000:
            data = call(explorer, {**base_params, "page": page, "offset": offset}, key, sleep)
            result = data.get("result")
            if not isinstance(result, list):
                print(f"    [api {explorer['kind']}] status={data.get('status','?')} "
                      f"message={data.get('message')!r} result={str(result)[:160]!r}", file=sys.stderr)
                break
            if not result:
                break
            added = _collect(result, seen, out)
            if added == 0 or len(result) < offset:
                break
            page += 1
    else:  # block-range walking
        lo_param = "startblock" if "startblock" in base_params else "fromBlock"
        lo, guard = _blk(base_params.get(lo_param, 0)), 0
        while guard < 10000:
            guard += 1
            data = call(explorer, {**base_params, lo_param: lo, "offset": offset}, key, sleep)
            result = data.get("result")
            if not isinstance(result, list):
                print(f"    [api {explorer['kind']}] status={data.get('status','?')} "
                      f"message={data.get('message')!r} result={str(result)[:160]!r}", file=sys.stderr)
                break
            if not result:
                break
            before = len(out)
            _collect(result, seen, out)
            maxblk = max([_blk(r.get("blockNumber")) for r in result] + [lo])
            if len(out) == before or maxblk <= lo:
                break
            lo = maxblk
    return out


def transfer_params(explorer, addr):
    p = {"module": "account", "action": "tokentx", "contractaddress": addr, "sort": "asc"}
    if explorer["kind"] == "etherscan":      # Blockscout returns empty if given a block window
        p.update(startblock=0, endblock=99999999)
    return p


def log_params(explorer, addr):
    to_block = "latest" if explorer["kind"] == "etherscan" else 99999999  # Blockscout 500s on 'latest'
    return {"module": "logs", "action": "getLogs", "address": addr, "fromBlock": 0, "toBlock": to_block}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "..", "raw", "onchain"))
    ap.add_argument("--sleep", type=float, default=0.25)
    ap.add_argument("--chains", nargs="*", default=["gnosis", "optimism"])
    args = ap.parse_args()

    key = os.environ.get("ETHERSCAN_API_KEY")
    for chain in args.chains:
        explorer = EXPLORERS[chain]
        if explorer["kind"] == "etherscan" and not key:
            print(f"[skip] {chain}: needs ETHERSCAN_API_KEY (free, https://etherscan.io/myapikey)", file=sys.stderr)
            continue
        offset = 1000 if explorer["kind"] == "blockscout" else 10000
        cdir = os.path.join(args.out, chain)
        os.makedirs(cdir, exist_ok=True)
        for label, addr in ADDRESSES[chain].items():
            if label in TOKENS:
                rows = fetch_paged(explorer, transfer_params(explorer, addr), key, args.sleep, offset)
                _dump(os.path.join(cdir, f"transfers_{label}.json"), {"chain": chain, "address": addr, "rows": rows})
                print(f"  {chain}/{label}: {len(rows)} transfers")
            rows = fetch_paged(explorer, log_params(explorer, addr), key, args.sleep, min(offset, 1000))
            _dump(os.path.join(cdir, f"logs_{label}.json"), {"chain": chain, "address": addr, "rows": rows})
            print(f"  {chain}/{label}: {len(rows)} logs")
    print("Done. Raw onchain data in", args.out)


def _dump(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False)


if __name__ == "__main__":
    main()
