#!/usr/bin/env python3
"""Check a quote follow-up pack for the skill's hard rules. Sends nothing.
Usage: python3 check_followups.py <pack.md>
Exit 0 = PASS, 1 = FAIL. Passing does not prove the quote record matches the quote."""
import re
import sys
from pathlib import Path

MAX_WORDS = 120
PRICE = re.compile(r"[£$€]\s?\d+(?:,\d{3})*(?:\.\d+)?")
MONTHS = r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
DATE = re.compile(r"\b\d{1,2}(?:st|nd|rd|th)?\s+" + MONTHS + r"\b(?:\s+\d{4})?|\b\d{1,2}/\d{1,2}/\d{2,4}\b", re.I)
PRESSURE = [
    r"(?i)\b\d+\s?% off\b",
    r"(?i)\bdiscount",
    r"(?i)\bonly \d+ (?:slots?|spaces?|places?) left\b",
    r"(?i)\blast chance\b",
    r"(?i)\bact now\b",
    r"(?i)\bprices? (?:are|is) going up\b",
    r"(?i)\bguarantee",
    r"(?i)\bi haven'?t heard back\b",
    r"(?i)\bsorry to (?:chase|bother)\b",
]
DRAFT_MARK = re.compile(r"(?i)\*\*Follow-up draft \(not sent\):\*\*")
CHECK_TAG = re.compile(r"\[CHECK:[^\]]*\]")


def norm_date(s):
    s = re.sub(r"(?<=\d)(st|nd|rd|th)", "", s.strip(), flags=re.I)
    parts = s.split()
    if len(parts) >= 2:
        parts[1] = parts[1][:3].lower()
    return " ".join(parts[:2])


def body_of(item):
    m = DRAFT_MARK.search(item)
    if not m:
        return None, item
    rest = item[m.end():]
    sep = re.search(r"(?m)^---\s*$", rest)
    body = rest[sep.end():] if sep else rest
    return body, item[:m.start()]


def main(path):
    text = Path(path).read_text(encoding="utf-8")
    fails = []
    if not re.search(r"(?i)Status:\s*DRAFT\s*[-\u2013\u2014]\s*not sent", text):
        fails.append("MISSING: 'Status: DRAFT - not sent' at the top")
    if not re.search(r"(?im)^Reviewer:\s*\S", text):
        fails.append("MISSING: named Reviewer line")
    if not re.search(r"(?im)^Today:\s*\S", text):
        fails.append("MISSING: 'Today:' line (needed for timing and expiry)")
    items = re.split(r"(?m)^## ", text)[1:]
    if not items:
        fails.append("MISSING: no quote items (## headings)")
    drafts = 0
    for item in items:
        head = item.splitlines()[0].strip()
        status = re.search(r"(?im)^\*\*Status:\*\*(.*)$", item)
        status = status.group(1).strip().lower() if status else ""
        if not status:
            fails.append(f"MISSING: [{head}] no **Status:** line")
        if "**quote record:**" not in item.lower():
            fails.append(f"MISSING: [{head}] no quote record")
        if "missing information" not in item.lower():
            fails.append(f"MISSING: [{head}] no 'Missing information' section")
        body, record = body_of(item)
        if status.startswith("stop") or "not yet due" in status:
            if body is not None:
                fails.append(f"FORBIDDEN: [{head}] status is '{status}' but a follow-up draft was written")
            continue
        if body is None:
            fails.append(f"MISSING: [{head}] status '{status}' needs a follow-up draft")
            continue
        drafts += 1
        plain = CHECK_TAG.sub("", body)
        words = len(plain.split())
        if words > MAX_WORDS:
            fails.append(f"TOO LONG: [{head}] draft is {words} words (limit {MAX_WORDS})")
        q = plain.count("?")
        if q != 1:
            fails.append(f"QUESTIONS: [{head}] draft has {q} question marks; use exactly one clear next question")
        rec_prices = {p.replace(" ", "") for p in PRICE.findall(record)}
        for p in PRICE.findall(plain):
            if p.replace(" ", "") not in rec_prices:
                fails.append(f"FORBIDDEN: [{head}] price {p} in draft is not in this item's quote record")
        rec_dates = {norm_date(d) for d in DATE.findall(record)}
        for d in DATE.findall(plain):
            if norm_date(d) not in rec_dates:
                fails.append(f"FORBIDDEN: [{head}] date '{d}' in draft is not in this item's quote record")
        for pat in PRESSURE:
            if re.search(pat, plain):
                fails.append(f"FORBIDDEN: [{head}] discount, pressure or guilt wording: /{pat}/")
    if re.search(r"(?i)\b(sent|emailed) to (the )?customer\b", text):
        fails.append("FORBIDDEN: pack claims something was sent")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print(f"PASS: {len(items)} item(s), {drafts} draft(s); DRAFT label, reviewer, records and missing-info present; "
          "one question per draft; no unrecorded prices or dates; no pressure wording.")
    print("This does not prove the record matches the quote. A human still checks the figures and sends.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
