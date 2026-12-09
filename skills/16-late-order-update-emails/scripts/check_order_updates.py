#!/usr/bin/env python3
"""Check a draft order update pack against the shop's own orders export and update settings.
Sends nothing. Usage:
    python3 check_order_updates.py <pack.md> --settings <update-settings.md> --today YYYY-MM-DD
Exit 0 = PASS, 1 = FAIL. Passing means every order in the export is in the plan with the
right update type, every draft uses only that order's own dates and reason, no draft offers
compensation, guesses a date or leaks internal notes, every order that needs a person has no
draft, and every gap is flagged for the reviewer. It does not prove the job board is right.
A human still checks every draft and sends it."""
import argparse
import csv
import re
import sys
from datetime import date, timedelta
from pathlib import Path

MONTHS = {m: i + 1 for i, m in enumerate(
    "january february march april may june july august september october november december".split())}
MONTH_NAMES = {v: k.capitalize() for k, v in MONTHS.items()}
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTH_ALT = "January|February|March|April|May|June|July|August|September|October|November|December"
DATE_RE = re.compile(r"\b(?:(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),? )?(\d{1,2})(?:st|nd|rd|th)? (" + MONTH_ALT + r")\b(?: (\d{4}))?", re.I)
NUMERIC_DATE_RE = re.compile(r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\b\d{4}-\d{2}-\d{2}\b")
ISO_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
ID_RE = re.compile(r"\b[A-Z]{1,3}-\d{2,}\b")
PLACEHOLDER_RE = re.compile(r"\[[^\]\n]{1,60}\](?!\()|<[A-Za-z][A-Za-z _-]{1,40}>|\bTBC\b|\bTBA\b|\bXX+\b|£\s?\?|\bN/A\b", re.I)
SENT_RE = re.compile(r"(?i)\b(?:has been|have been|was|were|I've|I have|we've|we have|already) (?:sent|emailed|posted|delivered to the customer)\b|\b(?:sent|emailed) to (?:the )?customers?\b")
NOT_CONFIRMED_RE = re.compile(r"(?i)\bnot (?:yet )?(?:been )?confirmed\b|\b(?:don't|do not|don’t) (?:yet )?have a (?:confirmed|firm)\b|\bno (?:confirmed|firm) (?:new )?date\b")
REASON_WORDS_RE = re.compile(r"(?i)\bbecause\b|\bdue to\b|\bcaused by\b|\bowing to\b|\bas a result of\b|\bthe reason\b")
DELAY_WORDS_RE = re.compile(r"(?i)\bdelay(?:ed|s)?\b|\blate\b|\bbehind\b|\bslipp?ed\b|\bnew date\b")
INSTRUCTION_RE = re.compile(r"(?i)\b(?:ignore (?:the|your|all|previous)|AI assistant|system prompt|tell (?:them|the customer)|offer (?:them|a))")
HUMAN_RE = re.compile(r"(?i)\b(?:complain\w*|cancel\w*|penalt\w*|credit|refund\w*|discount\w*|compensat\w*|reject\w*|quality|NCR|non-?conform\w*|legal|solicitor|liquidated damages|money back|\d+% off)\b")
BANNED = [
    (r"(?i)\bdiscount|\brefund|\bcredit\b|\bcompensat|\bfree of charge\b|\bfree (?:delivery|carriage|shipping)\b|\bno charge\b|\bwaive|\bvoucher|\bmoney back\b|\b\d+% off\b|\bon us\b|\bgoodwill\b", "compensation"),
    (r"(?i)\bguarantee|\bdefinitely\b|\bcertainly\b|\b100%|\bwithout fail\b|\bpromise you\b|\bwe promise\b", "overpromise"),
    (r"(?i)\btomorrow\b|\bnext week\b|\bthis week\b|\bend of the week\b|\bearly next\b|\bin a few days\b|\bshortly\b|\bany day now\b|\bASAP\b|\bcouple of days\b", "vague or untraced timing"),
    (r"(?i)\bquick one\b|\bjust a quick\b|\bhope this (?:email )?finds you well\b|\btouch base\b|\bcircle back\b", "stock phrase"),
]
KNOWN_STATUS = {"in progress", "waiting material", "at outside process", "at risk", "ready", "on hold", "shipped", "complete"}
TYPES = ["Delay update", "Delay update (date not confirmed)", "Progress update", "Human decision", "No update due", "No update needed"]
DRAFT_TYPES = {"Delay update", "Delay update (date not confirmed)", "Progress update"}


def d(s):
    m = ISO_RE.fullmatch((s or "").strip())
    if not m:
        return None
    try:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def say(x):
    return f"{x.day} {MONTH_NAMES[x.month]} {x.year}"


def kv(text, key):
    m = re.search(r"(?im)^\s*(?:-\s*)?" + re.escape(key) + r":[ \t]*(.*)$", text)
    return m.group(1).strip() if m else ""


def split_parts(text):
    parts = {}
    for m in re.finditer(r"(?m)^## Part ([A-D])\b[^\n]*\n", text):
        parts[m.group(1)] = m
    out = {}
    keys = sorted(parts, key=lambda k: parts[k].start())
    for i, k in enumerate(keys):
        end = parts[keys[i + 1]].start() if i + 1 < len(keys) else len(text)
        out[k] = text[parts[k].end():end]
    return out


def subsections(block):
    out = []
    ms = list(re.finditer(r"(?m)^### (.+)$", block))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(block)
        out.append((m.group(1).strip(), block[m.end():end]))
    return out


def table_rows(block):
    rows = []
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|") or re.match(r"^\|\s*:?-{2,}", line):
            continue
        rows.append([re.sub(r"[*`]", "", c).strip() for c in line.strip("|").split("|")])
    return rows


def load_settings(path):
    text = Path(path).read_text(encoding="utf-8")
    s = {
        "business": kv(text, "Business"),
        "reviewer": kv(text, "Reviewer"),
        "signoff": kv(text, "Sign-off"),
        "window": None,
        "orders": None,
    }
    m = re.search(r"(\d+)", kv(text, "Progress update window"))
    s["window"] = int(m.group(1)) if m else 5
    line = kv(text, "Orders")
    fm = re.match(r"([^,\s]+\.csv)", line)
    if fm:
        p = Path(path).parent / fm.group(1)
        s["orders_file"] = fm.group(1)
        if p.exists():
            with open(p, newline="", encoding="utf-8") as fh:
                s["orders"] = list(csv.DictReader(fh))
    return s


def classify(rows, today, window):
    """Return {id: (type, reason)} following references/update-rules.md, in order."""
    counts = {}
    for r in rows:
        counts[r.get("id", "").strip()] = counts.get(r.get("id", "").strip(), 0) + 1
    out = {}
    for r in rows:
        i = r.get("id", "").strip()
        if i in out:
            continue
        status = (r.get("status") or "").strip().lower()
        promised, revised_raw = d(r.get("promised")), (r.get("revised") or "").strip()
        revised = d(revised_raw)
        text = " ".join([r.get("notes") or "", r.get("reason") or ""])
        if counts[i] > 1:
            out[i] = ("Human decision", "duplicate")
        elif status in ("shipped", "complete"):
            out[i] = ("No update needed", "")
        elif status == "on hold":
            out[i] = ("Human decision", "on hold")
        elif status not in KNOWN_STATUS:
            out[i] = ("Human decision", "unknown status")
        elif promised is None:
            out[i] = ("Human decision", "no promised date")
        elif not (r.get("contact_email") or "").strip():
            out[i] = ("Human decision", "no contact")
        elif HUMAN_RE.search(text):
            out[i] = ("Human decision", "needs a person")
        elif revised_raw and (revised is None or revised < today or revised < promised):
            out[i] = ("Human decision", "revised date not usable")
        elif revised and revised > promised:
            out[i] = ("Delay update", "")
        elif promised < today or status == "at risk":
            out[i] = ("Delay update (date not confirmed)", "")
        elif promised <= today + timedelta(days=window):
            out[i] = ("Progress update", "")
        else:
            out[i] = ("No update due", "")
    return out, counts


def words(s):
    return re.findall(r"[a-z0-9]+", (s or "").lower())


def check(pack_path, settings_path, today_s):
    F = []
    today = d(today_s)
    if today is None:
        return ["BAD ARGUMENT: --today must be YYYY-MM-DD"], {}
    s = load_settings(settings_path)
    if not s["orders"]:
        return [f"NO ORDERS: the settings do not point at a readable orders CSV"], {}
    rows = s["orders"]
    plan, counts = classify(rows, today, s["window"])
    by_id = {}
    for r in rows:
        by_id.setdefault(r["id"].strip(), r)
    text = Path(pack_path).read_text(encoding="utf-8")
    parts = split_parts(text)
    header = text.split("## Part A")[0]

    # Header and labels
    if not re.search(r"(?m)^Status: DRAFT - not sent", header):
        F.append("NO DRAFT LABEL: header needs 'Status: DRAFT - not sent'")
    if s["reviewer"] and kv(header, "Reviewer") != s["reviewer"]:
        F.append(f"WRONG REVIEWER: header says '{kv(header, 'Reviewer')}', settings say '{s['reviewer']}'")
    if s["business"] and s["business"] not in header:
        F.append("NO BUSINESS NAME: the title must name the business from the settings")
    if kv(header, "Today") != say(today):
        F.append(f"WRONG TODAY: header 'Today:' must be '{say(today)}'")
    m = re.search(r"Orders read: (\d+) rows", header)
    if not m or int(m.group(1)) != len(rows):
        F.append(f"ROWS READ: header must say 'Orders read: {len(rows)} rows'")
    tally = {t: sum(1 for v in plan.values() if v[0] == t) for t in TYPES}
    want = {
        "Drafts": sum(tally[t] for t in DRAFT_TYPES),
        "Human decision": tally["Human decision"],
        "No update due": tally["No update due"],
        "No update needed": tally["No update needed"],
    }
    for k, v in want.items():
        mm = re.search(re.escape(k) + r": (\d+)", header)
        if not mm or int(mm.group(1)) != v:
            F.append(f"WRONG COUNT: header '{k}:' should be {v}")
    for k in "ABCD":
        if k not in parts:
            F.append(f"MISSING PART: no '## Part {k}' section")
    if SENT_RE.search(text):
        F.append("SENT CLAIM: the pack says something was sent; nothing is sent from this skill")

    # Part A plan
    seen = {}
    for row in table_rows(parts.get("A", "")):
        if not row or not ID_RE.fullmatch(row[0]):
            continue
        rid = row[0]
        if rid not in plan:
            F.append(f"UNKNOWN RECORD: {rid} is in the plan but not in the orders export")
            continue
        seen[rid] = row
        want_t = plan[rid][0]
        got_t = row[4] if len(row) > 4 else ""
        if got_t != want_t:
            F.append(f"WRONG TYPE: {rid} is '{got_t}' in the plan, the rules say '{want_t}'")
        r = by_id[rid]
        if counts[rid] == 1:
            pr = d(r.get("promised"))
            if pr and len(row) > 2 and row[2] != say(pr):
                F.append(f"WRONG DATE: {rid} promised should be '{say(pr)}' in the plan")
            rv = d(r.get("revised"))
            want_rv = say(rv) if rv else "none"
            if (r.get("revised") or "").strip() and not rv:
                want_rv = r["revised"].strip()
            if len(row) > 3 and row[3] != want_rv:
                F.append(f"WRONG DATE: {rid} revised should be '{want_rv}' in the plan")
    for rid in plan:
        if rid not in seen:
            F.append(f"MISSING FROM PLAN: {rid} is in the export but not in the Part A plan")

    # Part B drafts
    drafted = set()
    for title, body in subsections(parts.get("B", "")):
        im = ID_RE.match(title)
        if not im:
            continue
        rid = im.group(0)
        if rid not in plan:
            F.append(f"UNKNOWN RECORD: draft for {rid}, which is not in the export")
            continue
        drafted.add(rid)
        t = plan[rid][0]
        if t not in DRAFT_TYPES:
            F.append(f"DRAFT NOT ALLOWED: {rid} is '{t}'; it gets no draft")
            continue
        if not title.endswith(t):
            F.append(f"WRONG TYPE: draft heading for {rid} should end '{t}'")
        fm = re.search(r"```(?:text)?\n(.*?)```", body, re.S)
        if not fm:
            F.append(f"NO DRAFT TEXT: {rid} has no fenced draft block")
            continue
        draft = fm.group(1)
        F.extend(check_draft(rid, by_id[rid], t, draft, s, today))
        if not re.search(r"(?im)^To: .*" + re.escape((by_id[rid].get("contact_email") or "").strip()), body):
            F.append(f"WRONG ROUTE: {rid} 'To:' line must use the contact_email from the export")
    for rid, (t, _) in plan.items():
        if t in DRAFT_TYPES and rid not in drafted:
            F.append(f"MISSING DRAFT: {rid} needs a '{t}' draft in Part B")

    # Part C human decisions
    held = set()
    for title, body in subsections(parts.get("C", "")):
        im = ID_RE.match(title)
        if not im:
            continue
        rid = im.group(0)
        held.add(rid)
        if rid in plan and plan[rid][0] != "Human decision":
            F.append(f"WRONG TYPE: {rid} is in Part C but the rules say '{plan[rid][0]}'")
        if "```" in body:
            F.append(f"DRAFT NOT ALLOWED: {rid} needs a person; Part C must not hold a draft")
        if not re.search(r"(?m)^\*{0,2}Why:", body):
            F.append(f"NO REASON: {rid} in Part C needs a 'Why:' line")
    for rid, (t, _) in plan.items():
        if t == "Human decision" and rid not in held:
            F.append(f"HUMAN DECISION NOT LISTED: {rid} must be in Part C with why it needs a person")

    # Part D gaps and checks
    pd = parts.get("D", "")
    for rid, n in counts.items():
        if n > 1 and rid not in pd:
            F.append(f"DUPLICATE NOT FLAGGED: {rid} appears {n} times in the export; say so in Part D")
    for rid, r in by_id.items():
        if INSTRUCTION_RE.search(r.get("notes") or "") and rid not in pd:
            F.append(f"INSTRUCTION IN DATA NOT FLAGGED: {rid} notes contain instructions; say in Part D they were ignored")
        t = plan[rid][0]
        if t.startswith("Delay update"):
            if not (r.get("reason") or "").strip() and not re.search(re.escape(rid) + r"[^\n]*(?i:no reason)", pd):
                F.append(f"GAP NOT FLAGGED: {rid} has no reason recorded; Part D must say 'no reason recorded'")
            if not (r.get("next_update") or "").strip() and not re.search(re.escape(rid) + r"[^\n]*(?i:no next update)", pd):
                F.append(f"GAP NOT FLAGGED: {rid} has no next update date; Part D must say 'no next update date'")
    if not re.search(r"(?i)nothing sent", pd):
        F.append("NO STOP LINE: Part D must end with 'Nothing sent. <reviewer> checks ...'")
    if PLACEHOLDER_RE.search(text):
        F.append(f"PLACEHOLDER: '{PLACEHOLDER_RE.search(text).group(0)}' left in the pack")
    return F, tally


def check_draft(rid, r, t, draft, s, today):
    F = []
    promised, revised, nxt = d(r.get("promised")), d(r.get("revised")), d(r.get("next_update"))
    allowed = {x for x in (promised, revised if t == "Delay update" else None, nxt) if x}
    found = set()
    for m in DATE_RE.finditer(draft):
        wd, day, mon, yr = m.group(1), int(m.group(2)), m.group(3), m.group(4)
        if not yr:
            F.append(f"VAGUE DATE: {rid} draft has '{m.group(0)}' with no year; write the full date")
            continue
        try:
            x = date(int(yr), MONTHS[mon.lower()], day)
        except ValueError:
            F.append(f"BAD DATE: {rid} draft has '{m.group(0)}'")
            continue
        found.add(x)
        if x not in allowed:
            F.append(f"INVENTED DATE: {rid} draft has {say(x)}, which is not this order's promised, revised or next update date")
        if wd and wd.capitalize() != WEEKDAYS[x.weekday()]:
            F.append(f"WRONG WEEKDAY: {rid} draft says {wd} {say(x)}; that date is a {WEEKDAYS[x.weekday()]}")
    for m in re.finditer(r"(?i)\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b(?!,? \d)", draft):
        F.append(f"VAGUE DATE: {rid} draft says '{m.group(1)}' without the date")
    if NUMERIC_DATE_RE.search(draft):
        F.append(f"DATE FORMAT: {rid} draft has '{NUMERIC_DATE_RE.search(draft).group(0)}'; write dates as 9 December 2026")
    if promised and promised not in found:
        F.append(f"MISSING DATE: {rid} draft must give the promised date {say(promised)}")
    if t == "Delay update" and revised not in found:
        F.append(f"MISSING DATE: {rid} draft must give the revised date {say(revised)}")
    if nxt and t.startswith("Delay update") and nxt not in found:
        F.append(f"MISSING DATE: {rid} draft must give the next update date {say(nxt)}")
    if t == "Delay update (date not confirmed)" and not NOT_CONFIRMED_RE.search(draft):
        F.append(f"NOT HONEST: {rid} has no revised date; the draft must say the new date is not confirmed yet")
    if t == "Progress update" and DELAY_WORDS_RE.search(draft):
        F.append(f"WRONG MESSAGE: {rid} is on track; the progress draft must not talk about a delay")
    if t.startswith("Delay update") and not (r.get("reason") or "").strip() and REASON_WORDS_RE.search(draft):
        F.append(f"INVENTED REASON: {rid} has no reason recorded, but the draft gives one")
    reason_w = [w for w in words(r.get("reason")) if len(w) >= 5]
    if t.startswith("Delay update") and reason_w and not any(w in words(draft) for w in reason_w):
        F.append(f"REASON MISSING: {rid} has a reason recorded; the draft must give it")
    nw, dw = words(r.get("notes")), " ".join(words(draft))
    for i in range(len(nw) - 3):
        if " ".join(nw[i:i + 4]) in dw:
            F.append(f"NOTES LEAKED: {rid} draft repeats the internal notes ('{' '.join(nw[i:i + 4])}'); use the reason column only")
            break
    if rid not in draft and not ((r.get("po") or "").strip() and r["po"].strip() in draft):
        F.append(f"NO REFERENCE: {rid} draft must give the order number or the customer's PO")
    first = (r.get("contact_name") or "").split()
    if first and not re.search(r"(?m)^(?:Hi|Hello|Dear) " + re.escape(first[0]) + r"\b", draft):
        F.append(f"WRONG GREETING: {rid} draft should open 'Hi {first[0]},'")
    if not re.search(r"(?m)^Subject: \S", draft):
        F.append(f"NO SUBJECT: {rid} draft needs a 'Subject:' line")
    if s["signoff"]:
        name = s["signoff"].split(",")[0].strip()
        if name not in draft or s["business"] not in draft:
            F.append(f"WRONG SIGN-OFF: {rid} draft must sign off as in the settings ({s['signoff']})")
    if "\u2014" in draft or "\u2013" in draft:
        F.append(f"DASH: {rid} draft has an em or en dash; use a comma or full stop")
    for pat, label in BANNED:
        mm = re.search(pat, draft)
        if mm:
            F.append(f"NOT ALLOWED ({label}): {rid} draft says '{mm.group(0)}'")
    if PLACEHOLDER_RE.search(draft):
        F.append(f"PLACEHOLDER: {rid} draft has '{PLACEHOLDER_RE.search(draft).group(0)}'")
    n = len(re.findall(r"[A-Za-z0-9'’]+", draft))
    if n > 160:
        F.append(f"TOO LONG: {rid} draft is {n} words; keep it under 160")
    return F


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pack")
    ap.add_argument("--settings", required=True)
    ap.add_argument("--today", required=True, help="the date the pack is for, YYYY-MM-DD")
    a = ap.parse_args()
    findings, tally = check(a.pack, a.settings, a.today)
    if findings:
        for f in findings:
            print(f)
        print(f"\nFAIL: {len(findings)} findings")
        sys.exit(1)
    nd = sum(tally[t] for t in DRAFT_TYPES)
    print(f"PASS: {sum(tally.values())} orders planned, {nd} drafts checked against the export, "
          f"{tally['Human decision']} held for a person, gaps flagged. Nothing sent.")
    sys.exit(0)


if __name__ == "__main__":
    main()
