#!/usr/bin/env python3
"""Chunked spaCy PERSON-entity scan over in-scope chat messages.

Accumulates candidate person-names (not already on the roster) into
meta/ner_candidates.json so a human can review before redacting.

Usage:
  python3 pipelines/discord/ner_scan.py --offset 0 --limit 7000
"""
import argparse, json, os, re, spacy
from collections import Counter

HERE=os.path.dirname(__file__); ROOT=os.path.join(HERE,"..","..")
CAND=os.path.join(ROOT,"meta","ner_candidates.json")
ROSTER=os.path.join(ROOT,"meta","redaction_roster.txt")

def load_roster():
    s=set()
    if os.path.exists(ROSTER):
        for line in open(ROSTER):
            line=line.strip()
            if line and not line.startswith("#"): s.add(line.lower())
    return s

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--offset",type=int,default=0)
    ap.add_argument("--limit",type=int,default=7000)
    a=ap.parse_args()
    roster=load_roster()
    texts=[]
    for l in open(os.path.join(ROOT,"normalized","chat_messages.jsonl")):
        r=json.loads(l)
        if r.get("scope")=="include":
            c=(r.get("content") or "").strip()
            if c: texts.append(c)
    total=len(texts)
    chunk=texts[a.offset:a.offset+a.limit]
    nlp=spacy.load("en_core_web_sm", disable=["tagger","parser","lemmatizer","attribute_ruler"])
    cnt=Counter()
    for d in nlp.pipe(chunk, batch_size=256):
        for e in d.ents:
            if e.label_!="PERSON": continue
            t=e.text.strip()
            # keep clean alphabetic name-like tokens, skip [REDACTED]
            if "REDACTED" in t: continue
            if not re.fullmatch(r"[A-Za-zÀ-ÿ'’.\- ]{2,30}", t): continue
            if t.lower() in roster: continue
            cnt[t]+=1
    # merge
    prev=Counter(json.load(open(CAND))) if os.path.exists(CAND) else Counter()
    prev.update(cnt)
    json.dump(dict(prev), open(CAND,"w"), ensure_ascii=False, indent=0)
    done=min(a.offset+a.limit,total)
    print(f"scanned {a.offset}..{done} of {total} | new candidates this chunk: {len(cnt)} | cumulative distinct: {len(prev)}")

if __name__=="__main__":
    main()
