#!/usr/bin/env python3
"""
Export TEC onchain activity (token transfers + contract event logs) for Gnosis and
Optimism into raw/onchain/, using the unified Etherscan V2 API.

Since Aug 2025, Etherscan uses ONE API key across all chains via a `chainid` param
(the old api.gnosisscan.io / api-optimistic.etherscan.io endpoints are deprecated).

  1. Create one free key at https://etherscan.io/myapikey  (sign in -> API Keys -> Add)
  2. export ETHERSCAN_API_KEY=...

Usage:
  ETHERSCAN_API_KEY=... python export_onchain.py --out ../../raw/onchain --sleep 0.25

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

API_BASE = "https://api.etherscan.io/v2/api"
CHAIN_IDS = {"gnosis": 100, "optimism": 10}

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


def call(chain_id: int, params: dict, key: str, sleep: float, attempt: int = 0):
    params = {**params, "chainid": chain_id, "apikey": key}
    qs = "&".join(f"{k}={v}" for k, v in params.items())
    req = urllib.request.Request(f"{API_BASE}?{qs}", headers={"User-Agent": "tec-archive/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if attempt < 5:
            time.sleep(2 ** attempt)
            return call(chain_id, params, key, sleep, attempt + 1)
        raise
    time.sleep(sleep)
    return data


def paged(chain_id, base_params, key, sleep):
    """Etherscan caps results at 10k; page until a short page is returned."""
    out, page = [], 1
    while True:
        data = call(chain_id, {**base_params, "page": page, "offset": 10000}, key, sleep)
        result = data.get("result")
        if not isinstance(result, list) or not result:
            break
        out.extend(result)
        if len(result) < 10000:
            break
        page += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "..", "raw", "onchain"))
    ap.add_argument("--sleep", type=float, default=0.25)
    ap.add_argument("--chains", nargs="*", default=["gnosis", "optimism"])
    args = ap.parse_args()

    key = os.environ.get("ETHERSCAN_API_KEY")
    if not key:
        print("Set ETHERSCAN_API_KEY (one key works for all chains; create at https://etherscan.io/myapikey).",
              file=sys.stderr)
        sys.exit(2)

    for chain in args.chains:
        chain_id = CHAIN_IDS[chain]
        cdir = os.path.join(args.out, chain)
        os.makedirs(cdir, exist_ok=True)
        for label, addr in ADDRESSES[chain].items():
            if label in TOKENS:
                rows = paged(chain_id, {"module": "account", "action": "tokentx",
                                        "contractaddress": addr, "startblock": 0,
                                        "endblock": 99999999, "sort": "asc"}, key, args.sleep)
                _dump(os.path.join(cdir, f"transfers_{label}.json"), {"chain": chain, "address": addr, "rows": rows})
                print(f"  {chain}/{label}: {len(rows)} transfers")
            rows = paged(chain_id, {"module": "logs", "action": "getLogs",
                                    "address": addr, "fromBlock": 0, "toBlock": "latest"}, key, args.sleep)
            _dump(os.path.join(cdir, f"logs_{label}.json"), {"chain": chain, "address": addr, "rows": rows})
            print(f"  {chain}/{label}: {len(rows)} logs")
    print("Done. Raw onchain data in", args.out)


def _dump(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False)


if __name__ == "__main__":
    main()
