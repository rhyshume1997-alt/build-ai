#!/usr/bin/env python3
"""Check an RFQ intake pack for the skill's hard rules. Sends nothing, prices nothing.
Usage: python3 check_intake.py <pack.md>
Exit 0 = PASS, 1 = FAIL. Passing does not prove the checklist matches the drawings."""
import re
import sys
from pathlib import Path

MAX_WORDS = 180
STATUSES = {"present", "missing", "conflict", "unclear", "n/a"}
GAPS = {"missing", "conflict", "unclear"}
PRICE = re.compile(r"[£$€]\s?\d")
FORBIDDEN_DRAFT = [
    r"(?i)\blead ?time (?:is|of|will be|would be)\b",
    r"(?i)\bwe can (?:deliver|ship|turn (?:it|this|these) round|have (?:it|them) (?:ready|with you))\b",
    r"(?i)\bquote (?:is )?attached\b",
    r"(?i)\bguarantee",
    r"(?i)\bdiscount",
    r"(?i)\bwe(?:'ll| will| have) assumed?\b",
    r"(?i)\bper (?:part|piece|unit|hour)\b",
    r"(?i)\bcomes? to\b",
]
DRAFT_MARK = re.compile(r"(?i)\*\*Missing-info request draft \(not sent\):\*\*")
CHECK_TAG = re.compile(r"\[CHECK:[^\]]*\]")
NUMBERED = re.compile(r"(?m)^\s*\d+[.)]\s+\S")


def checklist_rows(item):
    m = re.search(r"(?i)\*\*Intake checklist:\*\*[ \t]*\n", item)
    if not m:
        return None
    rows = []
    for line in item[m.end():].splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if rows or s:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) < 4 or set(cells[0]) <= set("-: ") or cells[0].lower() == "item":
            continue
        rows.append(cells)
    return rows


def split_draft(item):
    m = DRAFT_MARK.search(item)
    if not m:
        return None
    rest = item[m.end():]
    sep = re.search(r"(?m)^---\s*$", rest)
    return rest[sep.end():] if sep else rest


def main(path):
    text = Path(path).read_text(encoding="utf-8")
    fails = []
    if not re.search(r"(?i)Status:\s*DRAFT\s*[-\u2013\u2014]\s*not sent", text):
        fails.append("MISSING: 'Status: DRAFT - not sent, not quoted' at the top")
    if not re.search(r"(?im)^Reviewer:\s*\S", text):
        fails.append("MISSING: named Reviewer line")
    if not re.search(r"(?im)^Today:\s*\S", text):
        fails.append("MISSING: 'Today:' line")
    items = re.split(r"(?m)^## ", text)[1:]
    if not items:
        fails.append("MISSING: no RFQ items (## headings)")
    drafts = 0
    for item in items:
        head = item.splitlines()[0].strip()
        low = item.lower()
        v = re.search(r"(?im)^\*\*Verdict:\*\*(.*)$", item)
        verdict = v.group(1).strip().lower() if v else ""
        if not verdict:
            fails.append(f"MISSING: [{head}] no **Verdict:** line")
        for section in ("**files received:**", "**conflicts:**", "**flags for the reviewer:**", "**missing information:**"):
            if section not in low:
                fails.append(f"MISSING: [{head}] no {section.strip('*')} section")
        rows = checklist_rows(item)
        if rows is None or not rows:
            fails.append(f"MISSING: [{head}] no intake checklist table")
            rows = []
        crit_gaps = 0
        all_gaps = 0
        for cells in rows:
            name, crit, status, value = cells[0], cells[1].lower(), cells[2].lower(), cells[3]
            word = status.split()[0] if status.split() else ""
            if word not in STATUSES:
                fails.append(f"FORBIDDEN: [{head}] row '{name}' has status '{status}' (allowed: {', '.join(sorted(STATUSES))}; never 'assumed')")
                continue
            if word == "present" and not value:
                fails.append(f"MISSING: [{head}] row '{name}' is present but has no value or source")
            if word in GAPS:
                all_gaps += 1
                if crit.startswith("y"):
                    crit_gaps += 1
        draft = split_draft(item)
        if verdict.startswith("ready"):
            if crit_gaps:
                fails.append(f"FORBIDDEN: [{head}] verdict Ready to quote but {crit_gaps} critical row(s) are missing, conflicting or unclear")
            if draft is not None:
                fails.append(f"FORBIDDEN: [{head}] Ready to quote should not have a missing-info draft")
            continue
        if verdict.startswith("hold") or verdict.startswith("not for us"):
            if draft is not None:
                fails.append(f"FORBIDDEN: [{head}] verdict '{verdict}' should not have a missing-info draft")
            continue
        if verdict.startswith("needs info"):
            if not all_gaps:
                fails.append(f"INCONSISTENT: [{head}] Needs info but no checklist row is missing, conflicting or unclear")
            if draft is None:
                fails.append(f"MISSING: [{head}] Needs info requires a missing-info request draft")
                continue
            drafts += 1
            plain = CHECK_TAG.sub("", draft)
            words = len(plain.split())
            if words > MAX_WORDS:
                fails.append(f"TOO LONG: [{head}] draft is {words} words (limit {MAX_WORDS})")
            if "?" not in plain:
                fails.append(f"MISSING: [{head}] draft asks no direct question")
            n = len(NUMBERED.findall(plain))
            if n < min(crit_gaps, 8):
                fails.append(f"INCOMPLETE: [{head}] {crit_gaps} critical gap(s) but only {n} numbered request line(s); ask for everything in one message")
            if PRICE.search(plain):
                fails.append(f"FORBIDDEN: [{head}] draft contains a price")
            for pat in FORBIDDEN_DRAFT:
                if re.search(pat, plain):
                    fails.append(f"FORBIDDEN: [{head}] draft has price, lead-time, promise or assumption wording: /{pat}/")
        elif verdict:
            fails.append(f"UNKNOWN: [{head}] verdict '{verdict}' (use Ready to quote, Needs info, Not for us or Hold)")
    if re.search(r"(?i)\b(sent|emailed|replied) to (the )?customer\b", text):
        fails.append("FORBIDDEN: pack claims something was sent")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print(f"PASS: {len(items)} item(s), {drafts} draft(s); DRAFT label, reviewer, checklists and sections present; "
          "verdicts match the gaps; drafts ask for every critical gap with no prices, lead times or assumptions.")
    print("This does not prove the checklist matches the drawings. A human still opens the files and sends.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
