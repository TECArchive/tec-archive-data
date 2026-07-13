#!/usr/bin/env python3
"""
Build the researcher document release from the raw TECArchive folder.

- Dedupes ("Copy of ...", drafts, casing variants) to one canonical file per doc.
- Classifies each by Working Group / area and document type.
- SKIPS quarantined (credentials / mediation) and archive-process meta files.
- Substitutes the pre-redacted version for the UNSCRUB meeting notes.
- Scrubs personal names (roster) + emails + personal contact URLs from
  .md / .txt / .xlsx / .pptx.  (Wallet addresses are public identifiers and kept.)
- Writes an organized tree  documents/<WG>/<Type>/<clean name>
  and per-WG + full .zip bundles under  bundles/.

Usage:
  python3 pipelines/docs/build_release.py --src "/path/TECArchive" --out .
"""
import argparse, glob, json, os, re, shutil, sys, zipfile

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, ".."))
from lib.redact import load_roster, build_name_pattern, EMAIL_RE, CONTACT_URL_RE, _contact_sub, redact_text  # noqa

QUARANTINE_KEYS = ["access document", "multisig", "laser tag",
                   "mediation form", "observation form", "self reflection",
                   "gravity call notes",            # most consent-sensitive: conflict-mediation notes
                   "twitter content planning"]      # 68 MB of embedded media; excluded for size

def is_meta(name):
    n = name.lower()
    return n.startswith("update.") or "tec archive" in n or "call for perspectives" in n or "timeline overview" in n or "forumtimeline" in n

def canon(n):
    b = n.rsplit(".", 1)[0].lower()
    b = re.sub(r"^unscrub(copy of )*", "", b)
    b = re.sub(r"^copy of ", "", b)
    b = re.sub(r"\s*copy(\s*\d+)?$", "", b)
    b = re.sub(r"\s*\(\d+\)$", "", b)
    return re.sub(r"[^a-z0-9]+", " ", b).strip()

def clean_name(n):
    base, ext = os.path.splitext(n)
    base = re.sub(r"^UNSCRUB(Copy of )*", "", base, flags=re.I)
    base = re.sub(r"^Copy of ", "", base)
    base = re.sub(r"\s*copy( \d+)?$", "", base, flags=re.I)
    base = re.sub(r"\s*\(\d+\)$", "", base)
    return base.strip() + ext

def classify(name):
    n = name.lower()
    wg = "General & Foundational"
    if any(k in n for k in ["gravity", "graviton", "mediat", "observation form"]): wg = "Gravity WG"
    elif "communitas" in n: wg = "Communitas WG"
    elif "steward" in n: wg = "Community Stewards WG"
    elif "legal" in n: wg = "Legal WG"
    elif "transparency" in n: wg = "Transparency WG"
    elif "hatch outreach" in n: wg = "Hatch Outreach WG"
    elif "tech spec" in n: wg = "Tech Spec WG"
    elif any(k in n for k in ["0mega", "omega", "consilience", "ethics participatory", "research methods", "computer-aided"]): wg = "WG Omega (Research)"
    elif "soft gov" in n: wg = "Soft Gov"
    elif any(k in n for k in ["reward", "praise", "sourcecred", "acknowledging", "quantif", "contributor factor"]): wg = "Rewards WG"
    elif any(k in n for k in ["comms", "commons swarm", "twitter", "content", "seo", "youtube", "news", "animation", "video", "translations", "logo", "curate"]): wg = "Communications & Commons Swarm"
    elif any(k in n for k in ["param", "bonding curve", "what-if", "simulator", "tokenlog"]): wg = "Economics & Params"
    elif any(k in n for k in ["onboard", "stakeholder"]): wg = "Onboarding"
    t = "Documents"
    if "manifesto" in n: t = "Manifestos"
    elif "retire" in n: t = "Retirement records"
    elif "audit" in n: t = "Audits"
    elif any(k in n for k in ["agenda", "notes", "sync", "recap", "weekly", "retrospective", "minutes"]): t = "Agendas & notes"
    elif any(k in n for k in ["proposal", "roadmap", "brief", "spec", "draft"]): t = "Proposals & specs"
    elif any(k in n for k in ["covenant", "code of conduct", "guideline", "terms", "accountability", "protocol", "agreements", "checklist", "template", "offboarding", "zenhub"]): t = "Policy & process"
    elif any(k in n for k in ["handbook", "cryptoeconomics doc", "index"]): t = "Guides & reference"
    if name.lower().endswith(".xlsx"): t = "Spreadsheets & data"
    if name.lower().endswith(".pptx"): t = "Presentations"
    return wg, t

def scrub_text(s, name_pat, phones=True):
    if not s: return s
    return redact_text(s, name_pat) if phones else \
        (name_pat.sub("[REDACTED]", CONTACT_URL_RE.sub(_contact_sub, EMAIL_RE.sub("[REDACTED]", s))) if name_pat
         else CONTACT_URL_RE.sub(_contact_sub, EMAIL_RE.sub("[REDACTED]", s)))

def scrub_md(src, dst, name_pat):
    open(dst, "w", encoding="utf-8").write(scrub_text(open(src, encoding="utf-8", errors="replace").read(), name_pat))

def scrub_xlsx(src, dst, name_pat):
    from openpyxl import load_workbook
    wb = load_workbook(src)
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str):
                    c.value = scrub_text(c.value, name_pat, phones=False)  # keep numeric-looking data intact
    wb.save(dst)

def scrub_pptx(src, dst, name_pat):
    from pptx import Presentation
    prs = Presentation(src)
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    for run in para.runs:
                        run.text = scrub_text(run.text, name_pat)
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            tf = slide.notes_slide.notes_text_frame
            for para in tf.paragraphs:
                for run in para.runs:
                    run.text = scrub_text(run.text, name_pat)
    prs.save(dst)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", default=".")
    ap.add_argument("--roster", default=os.path.join(HERE, "..", "..", "meta", "redaction_roster.txt"))
    ap.add_argument("--resume", action="store_true", help="skip already-scrubbed files; don't wipe output")
    a = ap.parse_args()
    name_pat = build_name_pattern(load_roster(a.roster)) if os.path.exists(a.roster) else None

    src, out = a.src, a.out
    docs_dir = os.path.join(out, "documents"); bundles = os.path.join(out, "bundles")
    if not a.resume:
        if os.path.isdir(docs_dir): shutil.rmtree(docs_dir)
        if os.path.isdir(bundles): shutil.rmtree(bundles)
    os.makedirs(docs_dir, exist_ok=True); os.makedirs(bundles, exist_ok=True)
    redacted_dir = os.path.join(src, "redacted")

    files = sorted(glob.glob(os.path.join(src, "*.md")) + glob.glob(os.path.join(src, "*.xlsx")) + glob.glob(os.path.join(src, "*.pptx")))
    picked = {}   # canon -> chosen source path
    for f in files:
        b = os.path.basename(f)
        if is_meta(b): continue
        k = canon(b)
        # prefer a non-"Copy of"/UNSCRUB variant as canonical display source
        if k not in picked or (b.lower().startswith(("copy of", "unscrub")) is False and picked[k][1]):
            picked[k] = (f, b.lower().startswith(("copy of", "unscrub")))

    manifest = []; skipped = {"quarantine": [], "error": []}
    for k, (f, _) in sorted(picked.items()):
        b = os.path.basename(f)
        low = b.lower()
        if any(q in low for q in QUARANTINE_KEYS):
            skipped["quarantine"].append(b); continue
        # UNSCRUB meeting notes: use the already-redacted counterpart if present
        srcfile = f
        if b.startswith("UNSCRUB"):
            cands = glob.glob(os.path.join(redacted_dir, "*redacted*.md"))
            m = [c for c in cands if canon(os.path.basename(c)).split()[0:2] == k.split()[0:2]]
            if m: srcfile = m[0]
        wg, typ = classify(b)
        dest_dir = os.path.join(docs_dir, wg, typ); os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, clean_name(os.path.basename(srcfile)).replace(" (redacted)", ""))
        if a.resume and os.path.exists(dest):
            manifest.append({"file": os.path.relpath(dest, out), "working_group": wg, "type": typ}); continue
        try:
            ext = srcfile.lower().rsplit(".", 1)[-1]
            print("scrub:", os.path.basename(dest)); sys.stdout.flush()
            if ext in ("md", "txt"): scrub_md(srcfile, dest, name_pat)
            elif ext == "xlsx": scrub_xlsx(srcfile, dest, name_pat)
            elif ext == "pptx": scrub_pptx(srcfile, dest, name_pat)
            manifest.append({"file": os.path.relpath(dest, out), "working_group": wg, "type": typ})
        except Exception as e:
            skipped["error"].append(f"{b}: {e}")

    # per-WG zips + full zip
    def zipdir(folder, zippath):
        with zipfile.ZipFile(zippath, "w", zipfile.ZIP_DEFLATED) as z:
            for root, _, fs in os.walk(folder):
                for fn in fs:
                    p = os.path.join(root, fn)
                    z.write(p, os.path.relpath(p, os.path.dirname(folder)))
    for wg in sorted(os.listdir(docs_dir)):
        wgp = os.path.join(docs_dir, wg)
        if os.path.isdir(wgp):
            zipdir(wgp, os.path.join(bundles, re.sub(r"[^A-Za-z0-9]+", "-", wg).strip("-") + ".zip"))
    zipdir(docs_dir, os.path.join(bundles, "tec-archive-documents-full.zip"))

    json.dump(manifest, open(os.path.join(out, "meta", "documents_manifest.json"), "w"), indent=2, ensure_ascii=False)
    from collections import Counter
    print(f"Released {len(manifest)} documents into documents/ + {len(os.listdir(bundles))} zip bundles.")
    print("Quarantined (excluded):", len(skipped["quarantine"]))
    for q in skipped["quarantine"]: print("   -", q)
    if skipped["error"]:
        print("Errors:", len(skipped["error"]))
        for e in skipped["error"]: print("   !", e)
    print("\nDocuments per working group:")
    for wg, n in Counter(m["working_group"] for m in manifest).most_common():
        print(f"  {n:3}  {wg}")

if __name__ == "__main__":
    main()
