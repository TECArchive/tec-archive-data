#!/usr/bin/env python3
"""
Validate normalized JSONL datasets against the JSON Schemas in schemas/.

Usage:
  pip3 install jsonschema
  python3 pipelines/validate.py        # run from the repo root
"""
from __future__ import annotations
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAIRS = {
    "normalized/forum_topics.jsonl": "schemas/forum_topic.schema.json",
    "normalized/forum_posts.jsonl": "schemas/forum_post.schema.json",
    "normalized/chat_messages.jsonl": "schemas/chat_message.schema.json",
    "normalized/onchain_transfers.jsonl": "schemas/onchain_transfer.schema.json",
    "normalized/onchain_events.jsonl": "schemas/onchain_event.schema.json",
}


def main():
    try:
        import jsonschema
    except ImportError:
        print("Install the validator first:  pip3 install jsonschema")
        sys.exit(1)

    any_data = False
    total_bad = 0
    for data_rel, schema_rel in PAIRS.items():
        data = os.path.join(ROOT, data_rel)
        schema = os.path.join(ROOT, schema_rel)
        if not os.path.exists(data):
            print(f"skip (not exported yet): {data_rel}")
            continue
        any_data = True
        sch = json.load(open(schema))
        validator = jsonschema.Draft202012Validator(sch)
        n = bad = 0
        first_error = None
        for line in open(data, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            n += 1
            errs = sorted(validator.iter_errors(json.loads(line)), key=lambda e: e.path)
            if errs:
                bad += 1
                if first_error is None:
                    first_error = errs[0].message
        total_bad += bad
        msg = f"{data_rel}: {n} records, {bad} invalid"
        if first_error:
            msg += f"  (first error: {first_error})"
        print(msg)

    if not any_data:
        print("\nNothing to validate yet — run the export + normalize steps first.")
    sys.exit(1 if total_bad else 0)


if __name__ == "__main__":
    main()
