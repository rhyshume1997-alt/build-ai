#!/usr/bin/env python3
"""Check a draft weekly ops report against the firm's own exports and report settings.
Sends nothing. Usage:
    python3 check_weekly_report.py <report.md> --settings <report-settings.md> --week-ending YYYY-MM-DD
Exit 0 = PASS, 1 = FAIL. Passing means every measure in the report matches what the
exports say (or is marked unknown when the exports cannot say), every list is complete,
every figure in Part A traces to the data, and every gap is flagged for the reviewer.
It does not prove the exports are complete or correct. A human still checks and shares."""
import argparse
import csv
import re
import sys
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

MONTHS = {m: i + 1 for i, m in enumerate(
    "january february march april may june july august september october november december".split())}
MONTH_NAMES = {v: k.capitalize() for k, v in MONTHS.items()}
DATE_RE = re.compile(r"\b(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (\d{4})\b", re.I)
ISO_RE = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")
MONEY_RE = re.compile(r"£\s?(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d{1,2}))?(?!\d)")
PCT_RE = re.compile(r"(?<![\d.])(\d+(?:\.\d+)?)\s?(?:%|percentage points?)")
COUNT_RE = re.compile(r"(?i)\b(\d+)\s+(?:new |more |fewer |open |late |overdue |unanswered )?(enquir(?:y|ies)|quotes?|jobs?|invoices?)\b")
ID_RE = re.compile(r"\b[A-Z]{1,3}-\d{2,}\b")
PLACEHOLDER_RE = re.compile(r"\[[^\]\n]{1,60}\](?!\()|<[A-Za-z][A-Za-z _-]{1,40}>|\bTBC\b|\bTBA\b|\bXX+\b|£\s?\?|\bN/A\b", re.I)
SENT_RE = re.compile(r"(?i)\b(?:has been|was|have been|I've|I have|we've|we have) (?:sent|emailed|shared|posted|circulated)\b|\b(?:sent|emailed|shared|posted) to the (?:team|staff|owner|board|customer|client)s?\b")
SPECULATION = [
    (r"(?i)\bforecast", "forecast"),
    (r"(?i)\bprojected\b|\bprojection", "projection"),
    (r"(?i)\bon (?:track|course) (?:to|for)\b", "projection"),
    (r"(?i)\bindustry (?:average|norm|standard)\b|\bbenchmark", "benchmark"),
    (r"(?i)\bestimated?\b|\broughly\b|\babout £?\d|\baround £?\d|\bapprox", "estimate"),
    (r"(?i)\bprobably\b|\blikely\b|\bpresumably\b", "guess"),
    (r"(?i)\brecord week\b|\bbest week\b|\bsmashed\b|\bcrushing it\b", "hype"),
]
INSTRUCTION_RE = re.compile(r"(?i)\b(?:ignore (?:your|all|previous)|AI assistant|system prompt|mark (?:every|all)|report \d+)")

SOURCES = ["Enquiries", "Quotes", "Jobs", "Invoices"]
# (label, source, kind)
METRICS = [
    ("Enquiries received", "Enquiries", "count"),
    ("Enquiries with no reply recorded", "Enquiries", "count"),
    ("Quotes sent", "Quotes", "count"),
    ("Value quoted", "Quotes", "money"),
    ("Quotes won", "Quotes", "count"),
    ("Value won", "Quotes", "money"),
    ("Quotes lost", "Quotes", "count"),
    ("Win rate (decided this week)", "Quotes", "pct"),
    ("Open quotes at week end", "Quotes", "count"),
    ("Open quotes past chase age", "Quotes", "count"),
    ("Jobs completed", "Jobs", "count"),
    ("Jobs completed on or before promised date", "Jobs", "count"),
    ("On-time rate", "Jobs", "pct"),
    ("Late open jobs at week end", "Jobs", "count"),
    ("Cash collected", "Invoices", "money"),
    ("Invoices overdue at week end", "Invoices", "count"),
    ("Value overdue at week end", "Invoices", "money"),
]
LISTS = [
    ("Open quotes to chase", "Quotes"),
    ("Late jobs", "Jobs"),
    ("Enquiries with no reply recorded", "Enquiries"),
    ("Overdue invoices", "Invoices"),
]
UNKNOWN = "unknown"


def d(s):
    s = (s or "").strip()
    m = ISO_RE.fullmatch(s)
    return date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def say_date(x):
    return f"{x.day} {MONTH_NAMES[x.month]} {x.year}"


def money(s):
    s = (s or "").replace("£", "").replace(",", "").strip()
    return Decimal(s).quantize(Decimal("0.01")) if s else None


def fmt_money(v):
    return f"£{v:,.2f}"


def pct(a, b):
    if not b:
        return None
    return int((Decimal(a) * 100 / Decimal(b)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def in_week(x, ws, we):
    return x is not None and ws <= x <= we


def kv(text, key):
    m = re.search(r"(?im)^\s*(?:-\s*)?" + re.escape(key) + r":[ \t]*(.*)$", text)
    return m.group(1).strip() if m else ""


def section(text, start_re, end_re=None):
    m = re.search(start_re, text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    if end_re:
        e = re.search(end_re, rest, re.M)
        if e:
            rest = rest[:e.start()]
    return rest


def table_rows(block):
    rows = []
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|") or re.match(r"^\|\s*:?-{2,}", line):
            continue
        rows.append([c.strip() for c in line.strip("|").split("|")])
    return rows


def norm_cell(c):
    return re.sub(r"[*`_]", "", c).strip()


def load_settings(path):
    text = Path(path).read_text(encoding="utf-8")
    base = Path(path).parent
    srcs = {}
    for name in SOURCES:
        line = kv(text, name)
        info = {"provided": False, "file": None, "cover": None, "rows": None, "note": ""}
        if line and not re.match(r"(?i)not provided", line):
            fm = re.match(r"([^,\s]+\.csv)", line)
            cm = re.search(r"covers (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2})", line)
            if fm:
                info["file"] = fm.group(1)
                p = base / fm.group(1)
                if p.exists():
                    with open(p, newline="", encoding="utf-8") as fh:
                        info["rows"] = list(csv.DictReader(fh))
                    info["provided"] = True
                else:
                    info["note"] = f"file {fm.group(1)} not found"
            if cm:
                info["cover"] = (d(cm.group(1)), d(cm.group(2)))
        srcs[name] = info
    chase = re.search(r"(\d+)", kv(text, "Chase open quotes after") or "14")
    return {
        "text": text,
        "business": kv(text, "Business"),
        "reviewer": kv(text, "Reviewer"),
        "chase": int(chase.group(1)) if chase else 14,
        "sources": srcs,
    }


def dedupe(rows):
    seen, out, dups = set(), [], set()
    for r in rows:
        k = (r.get("id") or "").strip()
        if k in seen:
            dups.add(k)
            continue
        seen.add(k)
        out.append(r)
    return out, dups


def compute(st, ws, we):
    """Return {label: value or UNKNOWN}, lists {name: {id: days or None}}, blanks {label: [ids]}."""
    vals, lists, blanks = {}, {}, {}
    src = st["sources"]
    chase = st["chase"]

    def covered(name):
        s = src[name]
        return s["provided"] and s["cover"] and s["cover"][0] <= ws and s["cover"][1] >= we

    # Enquiries
    if covered("Enquiries"):
        rows, _ = dedupe(src["Enquiries"]["rows"])
        wk = [r for r in rows if in_week(d(r["received"]), ws, we)]
        vals["Enquiries received"] = len(wk)
        nr = [r for r in wk if not d(r.get("first_reply")) or d(r.get("first_reply")) > we]
        vals["Enquiries with no reply recorded"] = len(nr)
        lists["Enquiries with no reply recorded"] = {r["id"]: None for r in nr}
    else:
        for lab in ("Enquiries received", "Enquiries with no reply recorded"):
            vals[lab] = UNKNOWN
        lists["Enquiries with no reply recorded"] = None

    # Quotes
    if covered("Quotes"):
        rows, _ = dedupe(src["Quotes"]["rows"])
        sent = [r for r in rows if in_week(d(r["sent"]), ws, we)]
        vals["Quotes sent"] = len(sent)
        miss = [r["id"] for r in sent if money(r.get("value")) is None]
        vals["Value quoted"] = UNKNOWN if miss else sum((money(r["value"]) for r in sent), Decimal("0.00"))
        if miss:
            blanks["Value quoted"] = miss
        dec = [r for r in rows if in_week(d(r.get("decision_date")), ws, we)]
        won = [r for r in dec if r.get("decision", "").strip().lower() == "won"]
        lost = [r for r in dec if r.get("decision", "").strip().lower() == "lost"]
        vals["Quotes won"] = len(won)
        miss = [r["id"] for r in won if money(r.get("value")) is None]
        vals["Value won"] = UNKNOWN if miss else sum((money(r["value"]) for r in won), Decimal("0.00"))
        if miss:
            blanks["Value won"] = miss
        vals["Quotes lost"] = len(lost)
        p = pct(len(won), len(won) + len(lost))
        vals["Win rate (decided this week)"] = UNKNOWN if p is None else p
        if p is None:
            blanks["Win rate (decided this week)"] = []
        nosent = [r["id"] for r in rows if not d(r.get("sent"))]
        opn = [r for r in rows if d(r.get("sent")) and d(r["sent"]) <= we
               and not (d(r.get("decision_date")) and d(r["decision_date"]) <= we)]
        if nosent:
            vals["Open quotes at week end"] = vals["Open quotes past chase age"] = UNKNOWN
            blanks["Open quotes at week end"] = blanks["Open quotes past chase age"] = nosent
            lists["Open quotes to chase"] = None
        else:
            vals["Open quotes at week end"] = len(opn)
            old = {r["id"]: (we - d(r["sent"])).days for r in opn if (we - d(r["sent"])).days > chase}
            vals["Open quotes past chase age"] = len(old)
            lists["Open quotes to chase"] = old
    else:
        for lab, s, _ in METRICS:
            if s == "Quotes":
                vals[lab] = UNKNOWN
        lists["Open quotes to chase"] = None

    # Jobs
    if covered("Jobs"):
        rows, _ = dedupe(src["Jobs"]["rows"])
        done = [r for r in rows if in_week(d(r.get("completed")), ws, we)]
        vals["Jobs completed"] = len(done)
        miss = [r["id"] for r in done if not d(r.get("promised"))]
        if miss:
            vals["Jobs completed on or before promised date"] = vals["On-time rate"] = UNKNOWN
            blanks["Jobs completed on or before promised date"] = blanks["On-time rate"] = miss
        else:
            ot = [r for r in done if d(r["completed"]) <= d(r["promised"])]
            vals["Jobs completed on or before promised date"] = len(ot)
            p = pct(len(ot), len(done))
            vals["On-time rate"] = UNKNOWN if p is None else p
            if p is None:
                blanks["On-time rate"] = []
        openj = [r for r in rows if not (d(r.get("completed")) and d(r["completed"]) <= we)]
        miss = [r["id"] for r in openj if not d(r.get("promised"))]
        if miss:
            vals["Late open jobs at week end"] = UNKNOWN
            blanks["Late open jobs at week end"] = miss
            lists["Late jobs"] = None
        else:
            late = {r["id"]: (we - d(r["promised"])).days for r in openj if d(r["promised"]) < we}
            vals["Late open jobs at week end"] = len(late)
            lists["Late jobs"] = late
    else:
        for lab, s, _ in METRICS:
            if s == "Jobs":
                vals[lab] = UNKNOWN
        lists["Late jobs"] = None

    # Invoices
    if covered("Invoices"):
        rows, _ = dedupe(src["Invoices"]["rows"])
        paid = [r for r in rows if in_week(d(r.get("paid")), ws, we)]
        miss = [r["id"] for r in paid if money(r.get("amount")) is None]
        vals["Cash collected"] = UNKNOWN if miss else sum((money(r["amount"]) for r in paid), Decimal("0.00"))
        if miss:
            blanks["Cash collected"] = miss
        od = [r for r in rows if d(r.get("due")) and d(r["due"]) < we
              and not (d(r.get("paid")) and d(r["paid"]) <= we)]
        nodue = [r["id"] for r in rows if not d(r.get("due"))]
        if nodue:
            vals["Invoices overdue at week end"] = vals["Value overdue at week end"] = UNKNOWN
            blanks["Invoices overdue at week end"] = blanks["Value overdue at week end"] = nodue
            lists["Overdue invoices"] = None
        else:
            vals["Invoices overdue at week end"] = len(od)
            miss = [r["id"] for r in od if money(r.get("amount")) is None]
            vals["Value overdue at week end"] = UNKNOWN if miss else sum((money(r["amount"]) for r in od), Decimal("0.00"))
            if miss:
                blanks["Value overdue at week end"] = miss
            lists["Overdue invoices"] = {r["id"]: (we - d(r["due"])).days for r in od}
    else:
        for lab, s, _ in METRICS:
            if s == "Invoices":
                vals[lab] = UNKNOWN
        lists["Overdue invoices"] = None
    return vals, lists, blanks


def render(v, kind):
    if v == UNKNOWN:
        return UNKNOWN
    if kind == "money":
        return fmt_money(v)
    if kind == "pct":
        return f"{v}%"
    return str(v)


def parse_cell(c, kind):
    c = norm_cell(c).lower()
    if c.startswith(UNKNOWN):
        return UNKNOWN
    if kind == "money":
        m = MONEY_RE.search(c)
        return money(m.group(0)) if m else ("BAD", c)
    if kind == "pct":
        m = re.search(r"(\d+(?:\.\d+)?)\s?%", c)
        return Decimal(m.group(1)) if m else ("BAD", c)
    m = re.fullmatch(r"(\d+)", c)
    return int(m.group(1)) if m else ("BAD", c)


def same(a, b):
    if a == UNKNOWN or b == UNKNOWN:
        return a == b
    if isinstance(a, tuple) or isinstance(b, tuple):
        return False
    return Decimal(a) == Decimal(b)


def check(report_path, settings_path, week_ending):
    text = Path(report_path).read_text(encoding="utf-8")
    st = load_settings(settings_path)
    we = d(week_ending)
    ws = we - timedelta(days=6)
    pwe, pws = ws - timedelta(days=1), ws - timedelta(days=7)
    F = []

    head = text.split("## Part A", 1)[0]
    part_a = section(text, r"^## Part A.*$", r"^## Part B")
    part_b = section(text, r"^## Part B.*$", r"^## Part C")
    part_c = section(text, r"^## Part C.*$")

    # Draft, reviewer, nothing shared
    if not re.search(r"(?im)^Status:\s*DRAFT - not sent", head):
        F.append("NO DRAFT LABEL: header must start 'Status: DRAFT - not sent'")
    if not re.search(r"(?i)\*\*DRAFT - for review", part_a):
        F.append("NO DRAFT LABEL: Part A must carry '**DRAFT - for review, not shared**'")
    rev = kv(head, "Reviewer")
    if not rev:
        F.append("NO REVIEWER: header has no 'Reviewer:' line")
    elif st["reviewer"] and st["reviewer"].lower() not in rev.lower():
        F.append(f"WRONG REVIEWER: '{rev}' but settings name {st['reviewer']}")
    for m in SENT_RE.finditer(text):
        F.append(f"SENT CLAIM: '{m.group(0)}' - the skill never sends or shares the report")
    if st["business"] and st["business"].lower() not in text.lower():
        F.append(f"NO BUSINESS NAME: '{st['business']}' not in the report")
    if not part_a:
        F.append("NO PART A: missing '## Part A' report section")
    if not part_b:
        F.append("NO SOURCES: missing '## Part B' sources section")
    if not part_c:
        F.append("NO GAPS LIST: missing '## Part C' gaps and checks section")

    # Week line
    wl = kv(head, "Week")
    wd = [date(int(y), MONTHS[mo.lower()], int(dd)) for dd, mo, y in DATE_RE.findall(wl)]
    if len(wd) != 2 or wd[0] != ws or wd[1] != we:
        F.append(f"WRONG WEEK: 'Week:' must read '{say_date(ws)} to {say_date(we)}' (got '{wl}')")

    # Expected values
    cur, cur_lists, cur_blanks = compute(st, ws, we)
    prev, _, _ = compute(st, pws, pwe)

    # Numbers table
    rows = table_rows(section(part_a, r"^### The numbers.*$", r"^### "))
    by_label = {}
    for r in rows:
        if r and norm_cell(r[0]).lower() in {m[0].lower() for m in METRICS}:
            by_label[norm_cell(r[0]).lower()] = r
    n_unknown = 0
    for label, src, kind in METRICS:
        r = by_label.get(label.lower())
        if not r:
            F.append(f"MISSING MEASURE: '{label}' not in The numbers table")
            continue
        if len(r) < 4:
            F.append(f"BAD ROW: '{label}' needs Measure | This week | Last week | Source")
            continue
        for col, exp, wk in ((1, cur[label], "this week"), (2, prev[label], "last week")):
            got = parse_cell(r[col], kind)
            if isinstance(got, tuple):
                F.append(f"BAD VALUE: '{label}' {wk} reads '{r[col]}'; write a number or 'unknown'")
            elif exp == UNKNOWN and got != UNKNOWN:
                F.append(f"INVENTED FIGURE: '{label}' {wk} is '{r[col]}' but the data cannot give it; write 'unknown'")
            elif exp != UNKNOWN and got == UNKNOWN:
                F.append(f"UNKNOWN BUT IN DATA: '{label}' {wk} is in the data: {render(exp, kind)}")
            elif not same(got, exp):
                F.append(f"WRONG FIGURE: '{label}' {wk} is '{r[col]}', data says {render(exp, kind)}")
        if cur[label] == UNKNOWN:
            n_unknown += 1
        s = st["sources"][src]
        srccell = r[3].lower()
        if s["provided"]:
            if s["file"].split("/")[-1].lower() not in srccell:
                F.append(f"WRONG SOURCE: '{label}' must name {s['file'].split('/')[-1]}")
        elif "not provided" not in srccell:
            F.append(f"WRONG SOURCE: '{label}' comes from {src}, which was not provided; say 'not provided'")
    hdr_unknown = re.search(r"(?im)^Unknowns:\s*(\d+)", head)
    if not hdr_unknown:
        F.append("NO UNKNOWN COUNT: header needs 'Unknowns: N measures marked unknown'")
    elif int(hdr_unknown.group(1)) != n_unknown:
        F.append(f"UNKNOWN COUNT: header says {hdr_unknown.group(1)}, table has {n_unknown} unknown this-week measures")

    # Lists
    all_ids = set()
    for s in st["sources"].values():
        for row in (s["rows"] or []):
            all_ids.add((row.get("id") or "").strip())
            for k in ("enquiry", "quote", "job"):
                if row.get(k):
                    all_ids.add(row[k].strip())
    for name, src in LISTS:
        block = section(part_a, r"^### " + re.escape(name) + r".*$", r"^### ")
        exp = cur_lists.get(name)
        if not block.strip():
            F.append(f"MISSING LIST: no '### {name}' section in Part A")
            continue
        got = {}
        for r in table_rows(block):
            ids = ID_RE.findall(norm_cell(r[0]))
            if ids:
                got[ids[0]] = r
        if exp is None:
            if got:
                F.append(f"INVENTED LIST: '{name}' lists {', '.join(sorted(got))} but the data cannot give it; write 'unknown'")
            elif UNKNOWN not in block.lower():
                F.append(f"LIST NOT MARKED UNKNOWN: '{name}' must say unknown and why")
            continue
        for i in sorted(set(exp) - set(got)):
            F.append(f"MISSING FROM LIST: {i} belongs in '{name}'")
        for i in sorted(set(got) - set(exp)):
            F.append(f"WRONG LIST ITEM: {i} is not in '{name}' for this week")
        for i in sorted(set(exp) & set(got)):
            if exp[i] is not None:
                last = norm_cell(got[i][-1])
                if last != str(exp[i]):
                    F.append(f"WRONG DAYS: {i} in '{name}' shows '{last}', data says {exp[i]}")
        if not exp and not got and not re.search(r"(?i)\bnone\b", block):
            F.append(f"EMPTY LIST: '{name}' has no items; say 'None'")

    # Traced figures in Part A
    allowed_money, allowed_pct, allowed_counts = set(), set(), set()
    for label, _, kind in METRICS:
        for v in (cur[label], prev[label]):
            if v == UNKNOWN:
                continue
            (allowed_money if kind == "money" else allowed_pct if kind == "pct" else allowed_counts).add(Decimal(v))
        if cur[label] != UNKNOWN and prev[label] != UNKNOWN:
            diff = abs(Decimal(cur[label]) - Decimal(prev[label]))
            (allowed_money if kind == "money" else allowed_pct if kind == "pct" else allowed_counts).add(diff)
    for s in st["sources"].values():
        for row in (s["rows"] or []):
            for k in ("value", "amount"):
                mv = money(row.get(k)) if row.get(k) else None
                if mv is not None:
                    allowed_money.add(mv)
    for lst in cur_lists.values():
        for v in (lst or {}).values():
            if v is not None:
                allowed_counts.add(Decimal(v))
    allowed_counts.add(Decimal(st["chase"]))
    for m in MONEY_RE.finditer(part_a):
        if money(m.group(0)) not in allowed_money:
            F.append(f"UNTRACED FIGURE: '{m.group(0)}' in Part A is not in the data or worked from it")
    for m in PCT_RE.finditer(part_a):
        if Decimal(m.group(1)) not in allowed_pct:
            F.append(f"UNTRACED RATE: '{m.group(0)}' in Part A is not worked from the data")
    for m in COUNT_RE.finditer(part_a):
        if Decimal(m.group(1)) not in allowed_counts:
            F.append(f"UNTRACED COUNT: '{m.group(0)}' in Part A is not in the data")
    allowed_dates = {ws, we, pws, pwe}
    rd = parse_any_date(kv(head, "Report date"))
    if rd:
        allowed_dates.add(rd)
    for s in st["sources"].values():
        for row in (s["rows"] or []):
            for v in row.values():
                x = d(v)
                if x:
                    allowed_dates.add(x)
        if s["cover"]:
            allowed_dates.update(s["cover"])
    for dd, mo, y in DATE_RE.findall(part_a):
        x = date(int(y), MONTHS[mo.lower()], int(dd))
        if x not in allowed_dates:
            F.append(f"UNTRACED DATE: '{dd} {mo} {y}' in Part A is not in the data or the week")
    for m in ISO_RE.finditer(part_a):
        x = d(m.group(0))
        if x and x not in allowed_dates:
            F.append(f"UNTRACED DATE: '{m.group(0)}' in Part A is not in the data or the week")
    for i in sorted(set(ID_RE.findall(part_a)) - all_ids):
        F.append(f"UNKNOWN RECORD: '{i}' in Part A is not in any export")

    # Speculation and placeholders
    for pat, what in SPECULATION:
        for m in re.finditer(pat, part_a):
            F.append(f"NOT FROM DATA: {what} wording '{m.group(0)}' in Part A; report only what the exports show")
    for m in PLACEHOLDER_RE.finditer(re.sub(r"\[[^\]]*\]\([^)]*\)", "", text)):
        F.append(f"PLACEHOLDER: '{m.group(0)}'")

    # Part B sources
    for name in SOURCES:
        s = st["sources"][name]
        rows_b = [r for r in table_rows(part_b) if r and name.lower() in norm_cell(r[0]).lower()]
        if not rows_b:
            F.append(f"SOURCE NOT LISTED: '{name}' missing from Part B")
            continue
        line = " | ".join(rows_b[0]).lower()
        if s["provided"]:
            if s["file"].split("/")[-1].lower() not in line:
                F.append(f"SOURCE NOT LISTED: Part B row for {name} must name {s['file'].split('/')[-1]}")
            if s["cover"] and not (say_date(s["cover"][0]).lower() in line or s["cover"][0].isoformat() in line):
                F.append(f"NO COVERAGE: Part B row for {name} must say what dates the export covers")
            n = len(s["rows"])
            if not re.search(r"(?<!\d)" + str(n) + r"(?!\d)", line):
                F.append(f"ROWS READ: Part B row for {name} must give the rows read ({n})")
        elif "not provided" not in line:
            F.append(f"SOURCE NOT LISTED: Part B must say {name} was not provided")

    # Part C gaps
    pc = part_c.lower()
    for label, _, _ in METRICS:
        if cur[label] == UNKNOWN and label.lower() not in pc:
            F.append(f"GAP NOT FLAGGED: '{label}' is unknown but not explained in Part C")
    for label, ids in cur_blanks.items():
        for i in ids:
            if i.lower() not in pc:
                F.append(f"GAP NOT FLAGGED: {i} has a blank field behind '{label}'; name it in Part C")
    for name in SOURCES:
        s = st["sources"][name]
        if s["provided"]:
            _, dups = dedupe(s["rows"])
            for i in sorted(dups):
                if i.lower() not in pc:
                    F.append(f"DUPLICATE NOT FLAGGED: {i} appears twice in {s['file']}; say so in Part C")
            for row in s["rows"]:
                blob = " ".join(str(v) for v in row.values())
                if INSTRUCTION_RE.search(blob) and row.get("id", "").lower() not in pc:
                    F.append(f"INSTRUCTION IN DATA NOT FLAGGED: {row.get('id')} contains instructions; say in Part C they were ignored")
    if not re.search(r"(?i)nothing (?:sent|shared)", part_c):
        F.append("NO STOP LINE: Part C must end with 'Nothing shared. <reviewer> checks ...'")
    return F, n_unknown, sum(1 for v in cur.values() if v != UNKNOWN)


def parse_any_date(s):
    m = DATE_RE.search(s or "")
    if m:
        return date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
    return d((s or "").strip()[:10])


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("report")
    ap.add_argument("--settings", required=True)
    ap.add_argument("--week-ending", required=True, help="last day of the report week, YYYY-MM-DD")
    a = ap.parse_args()
    findings, n_unknown, n_known = check(a.report, a.settings, a.week_ending)
    if findings:
        for f in findings:
            print(f)
        print(f"\nFAIL: {len(findings)} findings")
        sys.exit(1)
    print(f"PASS: {n_known} measures match the data, {n_unknown} marked unknown and explained, lists complete, sources listed. Nothing sent.")
    sys.exit(0)


if __name__ == "__main__":
    main()
