#!/usr/bin/env python3
"""Check an enquiry review queue for the skill's hard rules. Sends nothing.
Usage: python3 check_queue.py <queue.md>
Exit 0 = PASS, 1 = FAIL. Passing does not prove the facts are true."""
import re
import sys
from pathlib import Path

PROMISES = [
    r"(?i)we(?:'ll| will) (?:call|ring|phone) you (?:back )?(?:within|today|tomorrow|in the next)",
    r"(?i)someone will be (?:with you|there) (?:today|tomorrow|within)",
    r"(?i)\bwe guarantee\b",
    r"(?i)\bguaranteed (?:price|slot|date|delivery)\b",
]
PRICE = re.compile(r"[£$€]\s?\d+(?:,\d{3})*(?:\.\d+)?")
DRAFT_MARK = re.compile(r"(?i)\*\*Reply draft \(not sent\):\*\*")
HOLDING_MARK = re.compile(r"(?i)\*\*Holding line \(not sent\):\*\*")


def split_items(text):
    parts = re.split(r"(?m)^## ", text)
    return [p for p in parts[1:]]


def draft_body(item):
    m = DRAFT_MARK.search(item) or HOLDING_MARK.search(item)
    return item[m.end():] if m else ""


def main(path):
    text = Path(path).read_text(encoding="utf-8")
    fails = []
    if not re.search(r"(?i)Status:\s*DRAFT\s*[-\u2013\u2014]\s*not sent", text):
        fails.append("MISSING: 'Status: DRAFT - not sent' at the top")
    if not re.search(r"(?im)^Reviewer:\s*\S", text):
        fails.append("MISSING: named Reviewer line")
    items = split_items(text)
    if not items:
        fails.append("MISSING: no triage items (## headings)")
    for item in items:
        head = item.splitlines()[0].strip()
        low = head.lower()
        if "spam" in low or "supplier" in low:
            if DRAFT_MARK.search(item):
                fails.append(f"FORBIDDEN: [{head}] spam/supplier pitch should not get a reply draft")
            continue
        if "missing information" not in item.lower():
            fails.append(f"MISSING: [{head}] no 'Missing information' section")
        body = draft_body(item)
        if "complaint" in low:
            if DRAFT_MARK.search(item):
                fails.append(f"FORBIDDEN: [{head}] complaint has a full reply draft; use a holding line and route to a person")
            if len(body.split()) > 80:
                fails.append(f"FORBIDDEN: [{head}] complaint holding line is too long")
        if not body:
            fails.append(f"MISSING: [{head}] no reply draft or holding line")
            continue
        used = re.search(r"(?im)^\*\*Prices used:\*\*(.*)$", item)
        allowed = set(PRICE.findall(used.group(1))) if used else set()
        for p in PRICE.findall(body):
            if p not in allowed:
                fails.append(f"FORBIDDEN: [{head}] price {p} in draft not listed under 'Prices used' from the price rules")
        for pat in PROMISES:
            if re.search(pat, body):
                fails.append(f"FORBIDDEN: [{head}] promise not backed by the facts sheet: /{pat}/")
    if re.search(r"(?i)\b(sent|emailed) to (the )?customer\b", text):
        fails.append("FORBIDDEN: queue claims something was sent")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print(f"PASS: {len(items)} item(s); DRAFT label, reviewer, missing-info sections present; no unlisted prices or unbacked promises.")
    print("This does not prove the facts are true. A human still reviews and sends.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
