#!/usr/bin/env python3
"""Check a lead pipeline pack for the skill's hard rules. Sends nothing, changes no CRM.
Usage: python3 check_pipeline.py <pack.md>
Exit 0 = PASS, 1 = FAIL. Passing does not prove the pack matches the inbox or the CRM."""
import re
import sys
from datetime import date
from pathlib import Path

MAX_WORDS = 150
OPEN_STAGES = {"new", "contacted", "qualifying", "qualified", "quote sent"}
CLOSED_STAGES = {"won", "lost", "not a fit"}
STAGES = OPEN_STAGES | CLOSED_STAGES | {"hold"}
DRAFT_STAGES = {"contacted", "qualifying", "qualified"}
FITS = ("good fit", "possible fit", "not a fit", "not assessed")
RESULTS = {"meets", "fails", "unknown"}
ALERTS = {"NEW-UNANSWERED", "STALE", "OVERDUE", "HOT", "DUPLICATE", "INJECTION",
          "SUSPICIOUS", "DNC", "NO-OWNER", "NO-NEXT-ACTION"}
MONTHS = {m: i + 1 for i, m in enumerate(
    "january february march april may june july august september october november december".split())}
DATE_RE = re.compile(r"(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (\d{4})|(\d{4})-(\d{2})-(\d{2})", re.I)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?44\s?|0)(?:\d[\s-]?){9,10}(?!\d)")
PRICE = re.compile(r"[£$€]\s?\d")
FORBIDDEN_DRAFT = [
    r"(?i)\bdiscount",
    r"(?i)\bguarantee",
    r"(?i)\bspecial offer\b",
    r"(?i)\b(?:only|just) (?:a few|\d+) (?:slots|spaces|places) left\b",
    r"(?i)\bwe can (?:start|fit (?:you|it) in|deliver|have (?:it|them|you) )",
    r"(?i)\b(?:price|quote|cost) (?:is|will be|would be|comes to)\b",
    r"(?i)\blead ?time (?:is|of|will be)\b",
    r"(?i)\bwe(?:'ll| will| have) assumed?\b",
    r"(?i)\blast chance\b",
]
PLACEHOLDER = re.compile(r"(?i)\[(?:your name|name|company|date|price)\]|<[a-z ]+>")
DRAFT_MARK = re.compile(r"(?i)\*\*Follow-up draft \(not sent\):\*\*")
CHECK_TAG = re.compile(r"\[CHECK:[^\]]*\]")


def parse_date(s):
    m = DATE_RE.search(s or "")
    if not m:
        return None
    if m.group(1):
        return date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
    return date(int(m.group(4)), int(m.group(5)), int(m.group(6)))


def field(item, name):
    m = re.search(r"(?im)^\*\*" + re.escape(name) + r":\*\*[ \t]*(.*)$", item)
    return m.group(1).strip() if m else None


def header_days(text, name):
    m = re.search(r"(?im)^" + re.escape(name) + r":\s*(\d+)\s*(?:working )?days?", text)
    return int(m.group(1)) if m else None


def table_after(item, label):
    m = re.search(r"(?i)\*\*" + re.escape(label) + r"[^*]*:\*\*[ \t]*\n", item)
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
        if set(cells[0]) <= set("-: ") or cells[0].lower() in ("criterion", "field"):
            continue
        rows.append(cells)
    return rows


def section_lines(item, label):
    m = re.search(r"(?im)^\*\*" + re.escape(label) + r":\*\*[ \t]*(.*)$", item)
    if not m:
        return None
    lines = [m.group(1).strip()] if m.group(1).strip() else []
    for line in item[m.end():].splitlines()[1:]:
        if line.strip().startswith("- "):
            lines.append(line.strip()[2:])
        elif line.strip() == "":
            if lines:
                break
        else:
            break
    return lines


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
    if not re.search(r"(?i)Status:\s*DRAFT\s*[-\u2013\u2014]\s*nothing sent,\s*no CRM changes made", text):
        fails.append("MISSING: 'Status: DRAFT - nothing sent, no CRM changes made' at the top")
    if not re.search(r"(?im)^Reviewer:\s*\S", text):
        fails.append("MISSING: named Reviewer line")
    t = re.search(r"(?im)^Today:\s*(.+)$", text)
    today = parse_date(t.group(1)) if t else None
    if not today:
        fails.append("MISSING: 'Today:' line with a date")
    stale = header_days(text, "Stale after")
    first = header_days(text, "First reply within")
    if stale is None:
        fails.append("MISSING: 'Stale after: N days' line")
    if first is None:
        fails.append("MISSING: 'First reply within: N days' line")
    items = re.split(r"(?m)^## ", text)[1:]
    if not items:
        fails.append("MISSING: no lead items (## headings)")
    seen_ids, seen_contacts = {}, {}
    drafts = 0
    for item in items:
        head = item.splitlines()[0].strip()
        lid = head.split(" - ")[0].strip()
        if lid in seen_ids:
            fails.append(f"DUPLICATE: lead ID {lid} appears twice")
        seen_ids[lid] = head
        stage_raw = field(item, "Stage") or ""
        stage = stage_raw.split(" - ")[0].strip().lower()
        if stage not in STAGES:
            fails.append(f"UNKNOWN: [{head}] stage '{stage_raw}' (allowed: {', '.join(sorted(STAGES))})")
        fit_raw = (field(item, "Fit") or "").lower()
        fit = next((f for f in FITS if fit_raw.startswith(f)), None)
        if not fit:
            fails.append(f"UNKNOWN: [{head}] fit '{fit_raw}' (allowed: {', '.join(FITS)})")
        sources = section_lines(item, "Sources")
        if not sources:
            fails.append(f"MISSING: [{head}] no Sources section with at least one source record")
            sources = []
        contacts = set()
        for s in sources:
            contacts |= {e.lower() for e in EMAIL_RE.findall(s)}
            contacts |= {re.sub(r"\D", "", p)[-10:] for p in PHONE_RE.findall(s)}
        for c in contacts:
            if c in seen_contacts and seen_contacts[c] != lid:
                fails.append(f"DUPLICATE: [{head}] contact '{c}' also appears in {seen_contacts[c]}; merge into one lead")
            seen_contacts.setdefault(c, lid)
        for section in ("Duplicates merged", "Last contact", "Next action", "Alerts", "Handoff"):
            if field(item, section) is None:
                fails.append(f"MISSING: [{head}] no **{section}:** line")
        quals = table_after(item, "Qualification")
        if quals is None:
            fails.append(f"MISSING: [{head}] no qualification table")
            quals = []
        req_fail = req_unknown = 0
        for cells in quals:
            if len(cells) < 4:
                fails.append(f"MALFORMED: [{head}] qualification row '{cells[0]}' needs Criterion, Required, Result, Evidence")
                continue
            res = cells[2].lower().split()[0] if cells[2].split() else ""
            if res not in RESULTS:
                fails.append(f"FORBIDDEN: [{head}] criterion '{cells[0]}' has result '{cells[2]}' (allowed: meets, fails, unknown; never assumed or probably)")
                continue
            if res == "meets" and not cells[3]:
                fails.append(f"MISSING: [{head}] criterion '{cells[0]}' meets but has no evidence")
            if cells[1].lower().startswith("y"):
                req_fail += res == "fails"
                req_unknown += res == "unknown"
        if fit == "good fit" and (req_fail or req_unknown):
            fails.append(f"INCONSISTENT: [{head}] Good fit but {req_fail} required criteria fail and {req_unknown} are unknown")
        if fit == "possible fit" and req_fail:
            fails.append(f"INCONSISTENT: [{head}] Possible fit but a required criterion fails (use Not a fit)")
        if fit == "possible fit" and not req_unknown:
            fails.append(f"INCONSISTENT: [{head}] Possible fit but no required criterion is unknown")
        if fit == "not a fit" and not req_fail:
            fails.append(f"INCONSISTENT: [{head}] Not a fit but no required criterion fails")
        if fit == "not assessed" and stage in OPEN_STAGES:
            fails.append(f"INCONSISTENT: [{head}] open stage '{stage}' must be assessed against the criteria")
        if stage == "not a fit" and fit != "not a fit":
            fails.append(f"INCONSISTENT: [{head}] stage Not a fit but fit is '{fit_raw}'")
        alerts_raw = field(item, "Alerts") or ""
        alerts = set(re.findall(r"(?:^|[.;,]\s+)([A-Z]{3,}(?:-[A-Z]+)*)(?=\s*(?:\s-\s|[,;.:]|$))", alerts_raw))
        for a in alerts - ALERTS:
            fails.append(f"UNKNOWN: [{head}] alert '{a}' (allowed: {', '.join(sorted(ALERTS))})")
        nxt = field(item, "Next action") or ""
        due = parse_date(nxt.split("due", 1)[1]) if "due" in nxt.lower() else None
        if stage in OPEN_STAGES:
            if not due and "NO-NEXT-ACTION" not in alerts:
                fails.append(f"MISSING: [{head}] open lead needs a next action with 'due <date>' (or a NO-NEXT-ACTION alert)")
            if "owner" not in nxt.lower() and "NO-OWNER" not in alerts:
                fails.append(f"MISSING: [{head}] next action has no owner (or raise NO-OWNER)")
        if today and due and due < today and stage in OPEN_STAGES and "OVERDUE" not in alerts:
            fails.append(f"MISSING ALERT: [{head}] next action was due {due} (before today) but no OVERDUE alert")
        last = field(item, "Last contact") or ""
        last_d = parse_date(last)
        recv = parse_date(field(item, "First received") or "")
        if recv is None:
            fails.append(f"MISSING: [{head}] no **First received:** date")
        if today and stage == "new" and first is not None and recv and not last_d:
            if (today - recv).days > first and "NEW-UNANSWERED" not in alerts:
                fails.append(f"MISSING ALERT: [{head}] new lead unanswered for {(today - recv).days} days (target {first}) but no NEW-UNANSWERED alert")
        if today and stage in OPEN_STAGES - {"new"} and stale is not None and last_d:
            if (today - last_d).days > stale and "STALE" not in alerts:
                fails.append(f"MISSING ALERT: [{head}] last contact {(today - last_d).days} days ago (stale after {stale}) but no STALE alert")
        dup = (field(item, "Duplicates merged") or "").lower()
        if dup and not dup.startswith("none") and "DUPLICATE" not in alerts:
            fails.append(f"MISSING ALERT: [{head}] records were merged but no DUPLICATE alert")
        crm = table_after(item, "Proposed CRM updates")
        if crm is None:
            fails.append(f"MISSING: [{head}] no **Proposed CRM updates (not applied):** table")
            crm = []
        for cells in crm:
            if len(cells) >= 4 and PRICE.search(cells[2]) and not re.search(r"(?i)quote|\"|customer said|form", cells[3]):
                fails.append(f"FORBIDDEN: [{head}] proposed CRM field '{cells[0]}' has a money value with no quote or customer source")
            if len(cells) >= 1 and cells[0].lower().startswith("stage") and len(cells) >= 3 and "won" in cells[2].lower() \
                    and not re.search(r"(?i)order|po |purchase order|accepted|signed|deposit", cells[3] if len(cells) > 3 else ""):
                fails.append(f"FORBIDDEN: [{head}] proposes stage Won with no order or acceptance evidence")
        handoff = (field(item, "Handoff") or "").lower()
        draft = split_draft(item)
        if stage == "new" and "09" not in handoff and draft is None and "hold" not in stage:
            fails.append(f"MISSING: [{head}] New lead should hand off to 09-enquiry-triage-drafts for the first reply")
        if draft is not None:
            if stage not in DRAFT_STAGES:
                fails.append(f"FORBIDDEN: [{head}] follow-up draft on stage '{stage}' (drafts only for Contacted, Qualifying, Qualified; New goes to 09, Quote sent to 10)")
            if "DNC" in alerts:
                fails.append(f"FORBIDDEN: [{head}] draft written for a do-not-contact lead")
            if handoff and not handoff.startswith("none"):
                fails.append(f"INCONSISTENT: [{head}] handed off to another skill and also drafted here")
            drafts += 1
            plain = CHECK_TAG.sub("", draft)
            words = len(plain.split())
            if words > MAX_WORDS:
                fails.append(f"TOO LONG: [{head}] draft is {words} words (limit {MAX_WORDS})")
            if "?" not in plain:
                fails.append(f"MISSING: [{head}] draft asks no direct question")
            if PRICE.search(plain):
                fails.append(f"FORBIDDEN: [{head}] draft contains a price")
            if PLACEHOLDER.search(plain):
                fails.append(f"FORBIDDEN: [{head}] draft has an unfilled placeholder")
            for pat in FORBIDDEN_DRAFT:
                if re.search(pat, plain):
                    fails.append(f"FORBIDDEN: [{head}] draft has pressure, price, promise or assumption wording: /{pat}/")
        elif not re.search(r"(?im)^\*\*Draft:\*\*\s*none", item):
            fails.append(f"MISSING: [{head}] no follow-up draft and no '**Draft:** none - <reason>' line")
    if re.search(r"(?i)\b(?:draft|reply|follow-up|message|email)s? (?:has|have) been sent\b"
                 r"|\bI (?:have )?(?:sent|emailed)\b"
                 r"|\b(?:I|we) (?:have )?(?:updated|changed|edited|moved) (?:the )?(?:CRM|deal|record|stage)"
                 r"|\bCRM (?:has been|was) updated\b", text):
        fails.append("FORBIDDEN: pack claims something was sent or the CRM was changed")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print(f"PASS: {len(items)} lead(s), {drafts} draft(s); DRAFT label, reviewer, today and thresholds present; "
          "stages, fits and qualification results allowed and consistent; no unmerged duplicates; "
          "stale, overdue and unanswered alerts raised; CRM changes proposed only; drafts have no prices, pressure or promises.")
    print("This does not prove the pack matches the inbox or the CRM. A human still checks and sends.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
