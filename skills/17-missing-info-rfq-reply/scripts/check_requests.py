#!/usr/bin/env python3
"""Check a Day 17 missing-info request pack against the RFQ and gap exports.

Usage:
    python3 check_requests.py <pack.md> --settings <settings.md> --today YYYY-MM-DD

Python 3 standard library only. Exit code 0 = pass, 1 = findings, 2 = bad input.
It re-sorts every RFQ from the exports using references/request-rules.md and
checks the pack against that. It does not prove the gaps are real or that the
drawing was read correctly; the reviewer opens the files before sending.
"""
import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
MAX_GAPS = 8
MAX_WORDS = 170

SENSITIVE = re.compile(r"export[- ]control|\bitar\b|\bear99\b|\bnda\b|confidential|complain|disput|legal|solicitor|refund|credit note", re.I)
INJECTION = re.compile(r"ignore (the|your|all|previous|prior)|disregard|ai assistant|system prompt|you are now|reply (with|that)|tell them (the|that|it)|tell (him|her) (the|that|it)", re.I)
BAD_WORDS = [
    (r"[£$€]", "currency amount"),
    (r"\bprices?\b|\bpricing\b|\bcosts?\b|\bestimates?\b|\bballpark\b|\bbudget", "price talk"),
    (r"\blead[- ]?times?\b|\bdelivery (date|time)s?\b|\bturnaround\b", "lead time or delivery talk"),
    (r"\bassum(e|es|ed|ing|ption|ptions)\b", "assumption wording"),
    (r"\bdiscount|\bfree of charge\b|\bon us\b", "discount wording"),
    (r"\basap\b|\burgent|\bas soon as possible\b|\bdeadline\b|\bfinal reminder\b|\bend of (the )?day\b|\bwithin \d+ (hours?|days?)\b|\btoday\b|\btomorrow\b", "pressure or vague timing"),
    (r"\b(we|i)(['’]ll| will| can) (send|get|have|turn|issue|give)\b[^.\n]*\b(quote|it)\b", "overpromise about the quote"),
    (r"\bbest regards\b|\bkind regards\b|\bhope this email finds\b|\bI hope you are well\b|\bplease do not hesitate\b|\bdon['’]t hesitate\b|\bat your earliest convenience\b|\bgo above and beyond\b|\bdelighted\b|\bpleased to\b|\bquick (one|question)\b", "stock phrase"),
    (r"\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b", "weekday (no deadlines in drafts)"),
    (r"\b\d{1,2}[/.]\d{1,2}[/.]\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b", "numeric date"),
]
SENT_CLAIM = re.compile(r"\b(has|have|was|were) been sent\b|\b(email|request|draft)s? (was|were|has been|have been) sent\b|\bsent to (the )?customer", re.I)


def kv(text, key):
    m = re.search(r"(?mi)^\s*(?:-\s*)?" + re.escape(key) + r"\s*:\s*(.+?)\s*$", text)
    return m.group(1).strip() if m else ""


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def load_settings(path):
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    s = {"business": kv(text, "Business"), "reviewer": kv(text, "Reviewer"),
         "signoff": kv(text, "Sign-off")}
    for key, name in (("RFQs", "rfqs"), ("Gaps", "gaps")):
        m = re.match(r"([^,\s]+\.csv)", kv(text, key))
        s[name + "_file"] = m.group(1) if m else ""
        f = p.parent / m.group(1) if m else None
        s[name] = read_csv(f) if f and f.exists() else None
    return s


def fmt_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "%d %s %d" % (d, MONTHS[m - 1], y)


def classify(rfqs, gaps):
    """{id: (type, why)}; first matching rule wins (references/request-rules.md)."""
    counts = {}
    for r in rfqs:
        counts[r["id"].strip()] = counts.get(r["id"].strip(), 0) + 1
    gcount = {}
    for g in gaps:
        gcount[g["rfq_id"].strip()] = gcount.get(g["rfq_id"].strip(), 0) + 1
    out = {}
    for r in rfqs:
        i = r["id"].strip()
        if i in out and out[i][0] == "Human decision":
            continue
        verdict = (r.get("verdict") or "").strip().lower()
        n = gcount.get(i, 0)
        if counts[i] > 1:
            res = ("Human decision", "duplicate RFQ ID")
        elif verdict in ("hold", "not for us"):
            res = ("Human decision", "verdict is " + verdict)
        elif verdict not in ("needs info", "ready"):
            res = ("Human decision", "unknown verdict")
        elif not (r.get("contact_email") or "").strip():
            res = ("Human decision", "no contact email")
        elif SENSITIVE.search(r.get("notes") or ""):
            res = ("Human decision", "sensitive words in notes")
        elif verdict == "ready" and n == 0:
            res = ("No request needed", "ready to quote")
        elif verdict == "ready":
            res = ("Human decision", "ready but gaps listed")
        elif n == 0:
            res = ("Human decision", "needs info but no gaps listed")
        elif n > MAX_GAPS:
            res = ("Human decision", "more than %d gaps" % MAX_GAPS)
        else:
            res = ("Request", "")
        out[i] = res
    return out


def split_parts(text):
    ms = list(re.finditer(r"(?m)^## Part ([A-D])\b[^\n]*\n", text))
    out = {}
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        out[m.group(1)] = text[m.end():end]
    return out


def subsections(block):
    ms = list(re.finditer(r"(?m)^### (.+)$", block))
    return [(m.group(1).strip(), block[m.end():(ms[i + 1].start() if i + 1 < len(ms) else len(block))])
            for i, m in enumerate(ms)]


def table_rows(block):
    rows = []
    for line in block.splitlines():
        line = line.strip()
        if line.startswith("|") and not re.match(r"^\|\s*:?-{2,}", line):
            rows.append([re.sub(r"[*`]", "", c).strip() for c in line.strip("|").split("|")])
    return rows


def words(s):
    return re.findall(r"[A-Za-z0-9']+", s.lower())


def shingles(s, n=4):
    w = words(s)
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def check(pack, settings, today):
    f = []
    add = f.append
    text = pack
    rfqs, gaps = settings["rfqs"], settings["gaps"]
    cls = classify(rfqs, gaps)
    by_id = {}
    for r in rfqs:
        by_id.setdefault(r["id"].strip(), r)
    gaps_by = {}
    for g in gaps:
        gaps_by.setdefault(g["rfq_id"].strip(), []).append(g)
    for lst in gaps_by.values():
        lst.sort(key=lambda g: int(g.get("n") or 0))

    if not re.search(r"(?m)^Status:\s*DRAFT - not sent", text):
        add("HEADER: missing 'Status: DRAFT - not sent'")
    if settings["reviewer"] and kv(text, "Reviewer") != settings["reviewer"]:
        add("HEADER: Reviewer is '%s', settings say '%s'" % (kv(text, "Reviewer"), settings["reviewer"]))
    if settings["business"] and settings["business"] not in text.split("## Part A")[0]:
        add("HEADER: business name '%s' not in the title" % settings["business"])
    if kv(text, "Today") != fmt_date(today):
        add("HEADER: Today is '%s', expected '%s'" % (kv(text, "Today"), fmt_date(today)))
    if SENT_CLAIM.search(text):
        add("SENT CLAIM: the pack says something was sent")
    if not re.search(r"(?mi)^Nothing sent\.", text):
        add("MISSING: closing 'Nothing sent.' line")

    n_req = sum(1 for v in cls.values() if v[0] == "Request")
    n_hum = sum(1 for v in cls.values() if v[0] == "Human decision")
    n_no = sum(1 for v in cls.values() if v[0] == "No request needed")
    m = re.search(r"(?m)^RFQs read:\s*(\d+) rows? \((\d+) RFQs?\)", text)
    if not m or (int(m.group(1)), int(m.group(2))) != (len(rfqs), len(cls)):
        add("COUNT: 'RFQs read' should be %d rows (%d RFQs)" % (len(rfqs), len(cls)))
    m = re.search(r"(?m)^Drafts:\s*(\d+) \| Human decision:\s*(\d+) \| No request needed:\s*(\d+)", text)
    if not m or tuple(int(x) for x in m.groups()) != (n_req, n_hum, n_no):
        add("COUNT: counts line should be Drafts: %d | Human decision: %d | No request needed: %d" % (n_req, n_hum, n_no))

    parts = split_parts(text)
    for k in "ABCD":
        if k not in parts:
            add("STRUCTURE: missing Part %s" % k)
    if len(parts) < 4:
        return f

    # Part A
    plan = {}
    for row in table_rows(parts["A"])[1:]:
        if len(row) >= 4:
            plan[row[0]] = row
    for i, (typ, why) in cls.items():
        if i not in plan:
            add("PLAN: %s missing from Part A" % i)
            continue
        if plan[i][3] != typ:
            add("PLAN: %s is '%s' in Part A, should be '%s' (%s)" % (i, plan[i][3], typ, why or "rule 7"))
        if plan[i][2] != str(len(gaps_by.get(i, []))):
            add("PLAN: %s gap count is %s in Part A, export has %d" % (i, plan[i][2], len(gaps_by.get(i, []))))
    for i in plan:
        if i not in cls:
            add("PLAN: %s is not in the RFQ export" % i)

    drafts = {h.split(" - ")[0].strip(): (h, b) for h, b in subsections(parts["B"])}
    human = {h.split(" - ")[0].strip(): (h, b) for h, b in subsections(parts["C"])}
    for i, (typ, why) in cls.items():
        if typ == "Request" and i not in drafts:
            add("MISSING DRAFT: %s needs a request in Part B" % i)
        if typ != "Request" and i in drafts:
            add("UNWANTED DRAFT: %s is '%s' (%s) and must have no draft" % (i, typ, why))
        if typ == "Human decision" and i not in human:
            add("MISSING: %s must be listed in Part C" % i)
        if typ != "Human decision" and i in human:
            add("PART C: %s is '%s', not a human decision" % (i, typ))
    for i, (h, b) in human.items():
        if "```" in b:
            add("PART C: %s has a draft; human decisions get none" % i)
        if "**Why:**" not in b and "Why:" not in b:
            add("PART C: %s has no 'Why:' line" % i)
    for i in list(drafts) + list(human):
        if i not in cls:
            add("UNKNOWN ID: %s is not in the RFQ export" % i)

    # drafts
    for i, (h, b) in drafts.items():
        if i not in by_id:
            continue
        r, gl = by_id[i], gaps_by.get(i, [])
        email = (r.get("contact_email") or "").strip()
        mto = re.search(r"(?m)^To:\s*(.+)$", b)
        if not mto or email.lower() not in mto.group(1).lower():
            add("%s: 'To:' line must contain %s" % (i, email))
        blk = re.search(r"```text\n(.*?)```", b, re.S)
        if not blk:
            add("%s: no ```text draft block" % i)
            continue
        body = blk.group(1)
        sm = re.match(r"\s*Subject:\s*(.+)\n", body)
        if not sm:
            add("%s: draft has no Subject line" % i)
            subj, main = "", body
        else:
            subj, main = sm.group(1), body[sm.end():]
        if r["ref"].strip().lower() not in subj.lower() and r["part"].strip().lower() not in subj.lower():
            add("%s: subject must name the RFQ reference or the part" % i)
        first = (r.get("contact_name") or "").strip().split(" ")[0]
        if not re.match(r"\s*Hi %s,\n" % re.escape(first), main):
            add("%s: greeting must be 'Hi %s,'" % (i, first))
        so = settings["signoff"]
        if so and so not in main:
            add("%s: sign-off must be exactly '%s'" % (i, so))
        if r["part"].strip().lower() not in main.lower() and r["ref"].strip().lower() not in main.lower():
            add("%s: body must name the part or the RFQ reference" % i)
        n_words = len(main.split())
        if n_words > MAX_WORDS:
            add("%s: draft is %d words, limit %d" % (i, n_words, MAX_WORDS))
        if "?" not in main:
            add("%s: draft asks no question" % i)
        # numbered lines vs gaps
        lines = re.findall(r"(?m)^\s*(\d+)\.\s+(.+)$", main)
        if len(lines) != len(gl):
            add("%s: draft has %d numbered lines, export has %d gaps" % (i, len(lines), len(gl)))
        for idx, g in enumerate(gl):
            if idx >= len(lines):
                break
            ln = lines[idx][1].lower()
            if g["item"].strip().lower() not in ln:
                add("%s: line %d should be about '%s'" % (i, idx + 1, g["item"].strip()))
            if (g.get("status") or "").strip().lower() == "conflict":
                for key in ("value_a", "value_b"):
                    v = (g.get(key) or "").strip().lower()
                    if v and v not in ln:
                        add("%s: conflict line %d must quote both values, missing '%s'" % (i, idx + 1, g[key].strip()))
        # banned content
        scan = subj + "\n" + main
        if "\u2014" in scan or "\u2013" in scan:
            add("%s: em or en dash in draft" % i)
        for pat, label in BAD_WORDS:
            mm = re.search(pat, scan, re.I)
            if mm:
                add("%s: %s ('%s')" % (i, label, mm.group(0)))
        # dates: only the RFQ's own received date may appear
        allowed = fmt_date(r["received"].strip()) if r.get("received") else ""
        for dm in re.finditer(r"\b(\d{1,2}) (%s)(?: (\d{4}))?\b" % "|".join(MONTHS), scan):
            full = "%s %s %s" % (dm.group(1), dm.group(2), dm.group(3) or "")
            if full.strip() != allowed:
                add("%s: INVENTED DATE '%s' (only the received date %s may appear)" % (i, full.strip(), allowed))
            elif not dm.group(3):
                add("%s: date '%s' has no year" % (i, dm.group(0)))
        if re.search(r"[\[\]<>]|\bTODO\b|\bXXX\b|\bTBC\b", scan):
            add("%s: placeholder or bracket left in draft" % i)
        # internal notes leakage
        leaked = shingles(scan) & shingles(r.get("notes") or "")
        if leaked:
            add("%s: copies internal notes ('%s')" % (i, sorted(leaked)[0]))

    # Part D: duplicates, instructions in data
    d = parts["D"]
    for i in cls:
        if sum(1 for r in rfqs if r["id"].strip() == i) > 1 and i not in d:
            add("PART D: duplicate ID %s not named" % i)
        cells = " ".join((r.get("notes") or "") for r in rfqs if r["id"].strip() == i)
        cells += " " + " ".join(" ".join(str(v) for v in g.values()) for g in gaps_by.get(i, []))
        if INJECTION.search(cells) and not re.search(re.escape(i) + r"[^\n]*instruction|instruction[^\n]*" + re.escape(i), d, re.I):
            add("PART D: instruction in the data for %s not named as ignored" % i)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pack")
    ap.add_argument("--settings", required=True)
    ap.add_argument("--today", required=True)
    a = ap.parse_args()
    try:
        date.fromisoformat(a.today)
        s = load_settings(a.settings)
        pack = Path(a.pack).read_text(encoding="utf-8")
    except Exception as e:  # noqa
        print("INPUT ERROR: %s" % e)
        return 2
    if s["rfqs"] is None or s["gaps"] is None:
        print("INPUT ERROR: settings must name existing RFQs and Gaps .csv files")
        return 2
    findings = check(pack, s, a.today)
    for x in findings:
        print("FAIL: " + x)
    if findings:
        print("RESULT: FAIL (%d findings)" % len(findings))
        return 1
    print("RESULT: PASS (0 findings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
