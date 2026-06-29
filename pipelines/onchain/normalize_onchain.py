#!/usr/bin/env python3
"""
Normalize raw onchain exports (from export_onchain.py) into JSONL conforming to
schemas/onchain_transfer.schema.json and schemas/onchain_event.schema.json.

Onchain data is public; no redaction is applied (we do not de-anonymize wallets,
we simply record what is already on the public ledger).

Usage:
  python normalize_onchain.py --raw ../../raw/onchain --out ../../normalized
"""
from __future__ import annotations
import argparse
import datetime
import glob
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from lib.io_utils import write_jsonl, write_manifest  # noqa: E402

# label -> human contract name, for event annotation
LABELS = {
    "AugmentedBondingCurve": "Augmented Bonding Curve",
    "BondingCurveReserve": "Bonding Curve Reserve",
    "CommonPool": "Common Pool",
    "TokenManager": "Token Manager",
    "GardensDAO": "Gardens DAO (Conviction Voting)",
    "TEC_token": "TEC token",
    "TECClaim": "TEC Claim",
    "RedemptionClaim_dapp": "Redemption claim (dApp)",
}


def to_int(v):
    if v is None or v == "":
        return None
    if isinstance(v, str):
        s = v.strip()
        if s.lower().startswith("0x"):
            body = s[2:]
            return int(body, 16) if body else 0   # "0x" => 0
        return int(s) if s else None
    return int(v)


def iso(ts):
    n = to_int(ts)
    return datetime.datetime.utcfromtimestamp(n).isoformat() + "Z" if n else ""


def label_from_filename(path):
    base = os.path.basename(path)
    for prefix in ("transfers_", "logs_"):
        if base.startswith(prefix):
            return base[len(prefix):].rsplit(".", 1)[0]
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=os.path.join(os.path.dirname(__file__), "..", "..", "raw", "onchain"))
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "..", "normalized"))
    ap.add_argument("--meta", default=os.path.join(os.path.dirname(__file__), "..", "..", "meta"))
    args = ap.parse_args()

    transfers, events = [], []
    for path in sorted(glob.glob(os.path.join(args.raw, "*", "*.json"))):
        chain = os.path.basename(os.path.dirname(path))
        with open(path, encoding="utf-8") as fh:
            blob = json.load(fh)
        rows = blob.get("rows", [])
        label = label_from_filename(path)
        if os.path.basename(path).startswith("transfers_"):
            for r in rows:
                dec = to_int(r.get("tokenDecimal")) or 18
                raw_val = str(r.get("value", "0"))
                transfers.append({
                    "chain": chain,
                    "tx_hash": r.get("hash", ""),
                    "log_index": None,
                    "block_number": to_int(r.get("blockNumber")) or 0,
                    "timestamp": iso(r.get("timeStamp")),
                    "token": (r.get("contractAddress") or blob.get("address", "")).lower(),
                    "token_symbol": r.get("tokenSymbol"),
                    "from": (r.get("from") or "").lower(),
                    "to": (r.get("to") or "").lower(),
                    "value_raw": raw_val,
                    "value_decimal": (int(raw_val) / (10 ** dec)) if raw_val.isdigit() else None,
                })
        else:  # logs_*
            for r in rows:
                topics = r.get("topics", []) or []
                events.append({
                    "chain": chain,
                    "address": (r.get("address") or blob.get("address", "")).lower(),
                    "contract_label": LABELS.get(label, label),
                    "tx_hash": r.get("transactionHash", ""),
                    "log_index": to_int(r.get("logIndex")),
                    "block_number": to_int(r.get("blockNumber")) or 0,
                    "timestamp": iso(r.get("timeStamp")),
                    "event_name": None,
                    "topic0": topics[0] if topics else "",
                    "topics": topics,
                    "data": r.get("data", ""),
                    "decoded": None,
                })

    os.makedirs(args.out, exist_ok=True)
    tp = os.path.join(args.out, "onchain_transfers.jsonl")
    ep = os.path.join(args.out, "onchain_events.jsonl")
    n_t = write_jsonl(tp, transfers)
    n_e = write_jsonl(ep, events)
    write_manifest(os.path.join(args.meta, "manifest_onchain.json"), [tp, ep])
    print(f"Wrote {n_t} transfers, {n_e} events. Manifest in meta/manifest_onchain.json")


if __name__ == "__main__":
    main()
