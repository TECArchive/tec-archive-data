#!/usr/bin/env python3
"""
Export TEC onchain activity (token transfers + contract event logs) for Gnosis and
Optimism into raw/onchain/.

Per-chain explorer (both return Etherscan-compatible {status, message, result}):
  - Gnosis   -> Etherscan V2 API (needs a free ETHERSCAN_API_KEY; create at
               https://etherscan.io/myapikey). Gnosis (chainid 100) IS on the free tier.
  - Optimism -> Blockscout (https://optimism.blockscout.com/api). FREE, no key.
               (Etherscan's *free* tier does NOT cover Optimism, so we use Blockscout.)

Usage:
  ETHERSCAN_API_KEY=... python export_onchain.py --sleep 0.25          # both chains
  python export_onchain.py --chains optimism --sleep 0.5               # Optimism only (no key)

Outputs raw, source-native JSON per (chain, contract):
  raw/onchain/<chain>/transfers_<label>.json
  raw/onchain/<chain>/logs_<label>.json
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
    "gnosis": {"kind": "etherscan", "base": "https://api.etherscan.io/v2/api", "chainid": 100},
    "optimism": {"kind": "blockscout", "base": "https://optimism.blockscout.com/api"},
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
# Which labels are ERC-20 tokens (export transfers) vs plain contracts (export logs)
TOKENS = {"TEC_token"}


def _blk(v):
    if v is None or v == "":
        return 0
    if isinstance(v, str):
        s = v.strip()
        return int(s[2:] or "0", 16) if s.lower().startswith("0x") else (int(s) if s else 0)
    return int(v)


def call(explorer, params, key, sleep, attempt=0):
    p = dict(params)
    if explorer["kind"] == "etherscan":
        p["chainid"] = explorer["chainid"]
        p["apikey"] = key
    else:  # blockscout: no chainid; an optional key only raises rate limits
        bs_key = os.environ.get("BLOCKSCOUT_API_KEY")
        if bs_key:
            p["apikey"] = bs_key
    qs = "&".join(f"{k}={v}" for k, v in p.items())
    req = urllib.request.Request(f"{explorer['base']}?{qs}", headers={"User-Agent": "tec-archive/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if attempt < 5:
            time.sleep(2 ** attempt)
            return call(explorer, params, key, sleep, attempt + 1)
        raise
    time.sleep(sleep)
    return data


def fetch_paged(explorer, base_params, key, sleep, offset):
    """Collect all rows, advancing the lower block bound past explorer page caps.

    Works for both Etherscan (10k window cap) and Blockscout (which ignores page/offset
    and paginates by block). We advance the lower bound to the highest block seen and
    re-query; overlapping rows are de-duplicated. Terminates when a query adds no new
    rows or fails to advance.
    """
    lo_param = "startblock" if "startblock" in base_params else "fromBlock"
    out, seen, lo, guard = [], set(), _blk(base_params.get(lo_param, 0)), 0
    while True:
        guard += 1
        if guard > 10000:
            print(f"    [warn] pagination guard hit; stopping", file=sys.stderr)
            break
        data = call(explorer, {**base_params, lo_param: lo, "offset": offset}, key, sleep)
        result = data.get("result")
        if not isinstance(result, list):
            print(f"    [api {explorer['kind']}] status={data.get('status','?')} "
                  f"message={data.get('message')!r} result={str(result)[:200]!r}", file=sys.stderr)
            break
        if not result:
            break
        added, maxblk = 0, lo
        for r in result:
            rid = (r.get("hash") or r.get("transactionHash", ""), str(r.get("logIndex", "")),
                   r.get("from", ""), r.get("to", ""), str(r.get("value", "")))
            if rid in seen:
                continue
            seen.add(rid)
            out.append(r)
            added += 1
            b = _blk(r.get("blockNumber"))
            if b > maxblk:
                maxblk = b
        if added == 0 or maxblk <= lo:
            break
        lo = maxblk
    return out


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
        cdir = os.path.join(args.out, chain)
        os.makedirs(cdir, exist_ok=True)
        for label, addr in ADDRESSES[chain].items():
            if label in TOKENS:
                rows = fetch_paged(explorer, {"module": "account", "action": "tokentx",
                                              "contractaddress": addr, "startblock": 0,
                                              "endblock": 99999999, "sort": "asc"}, key, args.sleep, 10000)
                _dump(os.path.join(cdir, f"transfers_{label}.json"), {"chain": chain, "address": addr, "rows": rows})
                print(f"  {chain}/{label}: {len(rows)} transfers")
            # getLogs typically caps at 1000 rows/call
            rows = fetch_paged(explorer, {"module": "logs", "action": "getLogs",
                                          "address": addr, "fromBlock": 0, "toBlock": "latest"}, key, args.sleep, 1000)
            _dump(os.path.join(cdir, f"logs_{label}.json"), {"chain": chain, "address": addr, "rows": rows})
            print(f"  {chain}/{label}: {len(rows)} logs")
    print("Done. Raw onchain data in", args.out)


def _dump(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False)


if __name__ == "__main__":
    main()
