"""
Reusable redaction for TEC archive datasets.

Removes personal names (from a roster), emails, and phone numbers from free text,
and provides stable, irreversible pseudonymization of author handles.

Used by the normalize_* pipelines. The same roster/method was used to redact the
UNSCRUB working documents (see meta/REDACTION_LOG.md).
"""
from __future__ import annotations
import re
import os
import hashlib
import hmac
from typing import Iterable

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")
# Conservative phone matcher (international-ish); avoids matching long hashes.
PHONE_RE = re.compile(r"(?<!\w)(?:\+?\d{1,3}[\s.\-]?)?(?:\(?\d{2,4}\)?[\s.\-]?){2,4}\d{2,4}(?!\w)")
# Personal contact / social-profile URLs (a handle is personal PII). Org handles
# are allow-listed so links to community channels are preserved.
CONTACT_URL_RE = re.compile(
    r"https?://(?:t\.me|twitter\.com|x\.com|(?:www\.)?linkedin\.com/in|instagram\.com|discord\.com/users|medium\.com/@)/?([A-Za-z0-9_.\-]+)",
    re.I,
)
ORG_HANDLES = {"tecommons", "tepraise", "tokenengineeringcommons"}
PLACEHOLDER = "[REDACTED]"


def _contact_sub(m: "re.Match") -> str:
    handle = (m.group(1) or "").lower()
    return m.group(0) if handle in ORG_HANDLES else PLACEHOLDER


def load_roster(path: str) -> list[str]:
    """Load a newline-delimited roster of names/handles to redact.

    Lines beginning with '#' and blank lines are ignored. Lines may be
    'NN  Name' (count + name) or just 'Name'; we take the trailing token group.
    """
    names: set[str] = set()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            name = parts[1].strip() if len(parts) == 2 and parts[0].isdigit() else line
            if name:
                names.add(name)
    # longest-first so multi-word names match before their components
    return sorted(names, key=len, reverse=True)


def build_name_pattern(roster: Iterable[str]) -> re.Pattern | None:
    roster = [r for r in roster if r]
    if not roster:
        return None
    return re.compile(r"\b(" + "|".join(re.escape(n) for n in roster) + r")\b", re.IGNORECASE)


def redact_text(text: str, name_pattern: re.Pattern | None) -> str:
    if not text:
        return text
    # Redact structured PII (emails, phones, personal contact URLs) first so a
    # roster name inside one doesn't fragment the match, then redact roster names.
    text = EMAIL_RE.sub(PLACEHOLDER, text)
    text = PHONE_RE.sub(PLACEHOLDER, text)
    text = CONTACT_URL_RE.sub(_contact_sub, text)
    if name_pattern is not None:
        text = name_pattern.sub(PLACEHOLDER, text)
    return text


def author_ref(handle: str, mode: str = "hash", salt: str | None = None) -> str:
    """Map an author handle to a stable, irreversible reference.

    mode='hash'   -> 'anon_<8hex>' salted HMAC (same person => same token)
    mode='redact' -> '[REDACTED]'
    mode='keep'   -> the original handle (use only for already-public forum handles)
    """
    if not handle:
        return PLACEHOLDER
    if mode == "redact":
        return PLACEHOLDER
    if mode == "keep":
        return handle
    salt = salt or os.environ.get("TEC_PSEUDONYM_SALT", "")
    if not salt:
        raise RuntimeError("hash mode requires TEC_PSEUDONYM_SALT env var (keep it secret, do not commit).")
    digest = hmac.new(salt.encode(), handle.encode(), hashlib.sha256).hexdigest()[:8]
    return f"anon_{digest}"
