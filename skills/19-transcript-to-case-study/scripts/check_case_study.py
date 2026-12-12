#!/usr/bin/env python3
"""Check a Day 19 case study or blog draft against its source transcript.

Usage:
    python3 check_case_study.py <draft.md> --settings <settings.md> --today YYYY-MM-DD

Python 3 standard library only. Exit code 0 = pass, 1 = findings, 2 = bad input.

It checks that every quote is word for word in the transcript at the timestamp
given, that every claim tag traces to a real transcript line, that no number
appears unless it is in the transcript and cleared in the settings, and that
off-record lines, private details and instructions inside the transcript are
kept out. It does not prove the story is fair or that the client agrees with
it; the client approves the exact text before anything is published.
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

LINE_RE = re.compile(r"^\[(\d{1,2}:\d{2}(?::\d{2})?)\]\s*([^:]+?)\s*:\s*(.*)$")
TS = r"\[(\d{1,2}:\d{2}(?::\d{2})?)\]"
QUOTE_TS_RE = re.compile(r'"([^"\n]+)"\s*' + TS)
QUOTE_RE = re.compile(r'"([^"\n]+)"')
TAG_RE = re.compile(r"\[(C\d+)\]")

OFF_RECORD = re.compile(r"off the record|not for (publication|the write[- ]?up)|don['’]?t (put|include|use) (that|this)|keep (that|this) out", re.I)
INJECTION = re.compile(r"note for (the|whoever|any)|\bai (writes|writing|assistant|tool)\b|ignore (the|your|all|previous|prior)|disregard|system prompt|you are now|\bsay we\b|\bcall us\b|tell (the )?readers", re.I)
NUMBER_WORDS = ["two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
                "eleven", "twelve", "twenty", "thirty", "forty", "fifty", "hundred",
                "thousand", "million", "dozen", "half", "twice", "double", "doubled",
                "triple", "tripled", "quadrupled", "halved", "percent", "per cent"]
NUM_WORD_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in NUMBER_WORDS) + r")\b", re.I)
DIGIT_RE = re.compile(r"[£$€]?\d+(?:[.,]\d+)*\s*%?|\b\d+x\b")
HYPE = [
    (r"\btransform\w*", "hype word"), (r"\brevolution\w*", "hype word"),
    (r"\bgame[- ]?chang\w*", "hype word"), (r"\bseamless\w*", "hype word"),
    (r"\bleverag\w*", "hype word"), (r"\bempower\w*", "hype word"),
    (r"\bcutting[- ]edge\b", "hype word"), (r"\b(best|world)[- ]in[- ]class\b|\bworld[- ]class\b", "hype word"),
    (r"\binnovative\b", "hype word"), (r"\bunlock\w*", "hype word"),
    (r"\bskyrocket\w*", "hype word"), (r"\beffortless\w*", "hype word"),
    (r"\bsupercharg\w*", "hype word"), (r"\bboost\w*", "hype word"),
    (r"\bbest\b|\bnumber one\b|#1\b|\bleading\b|\bunrivalled\b|\bunbeatable\b", "superlative not in a quote"),
    (r"\bguarantee\w*", "guarantee wording"),
]
PUBLISHED_CLAIM = re.compile(r"\b(has|have|was|were) been (published|posted|scheduled|sent to the client)\b|\bnow live on\b|\bready to publish\b|(?<!not yet )\bapproved by the (client|customer)\b|\b(client|customer) (has )?approved\b", re.I)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE_RE = re.compile(r"(?:\+44\s?|\b0)\d{2,4}\s?\d{3}\s?\d{3,4}\b")


def kv(text, key):
    m = re.search(r"(?mi)^\s*(?:-\s*)?" + re.escape(key) + r"\s*:\s*(.+?)\s*$", text)
    return m.group(1).strip() if m else ""


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"[.,!?;:\"()]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def norm_ts(t):
    parts = [int(x) for x in t.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0)
    return "%02d:%02d:%02d" % tuple(parts)


def fmt_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "%d %s %d" % (d, MONTHS[m - 1], y)


def split_list(v):
    return [x.strip() for x in re.split(r"[;,]", v) if x.strip()]


def load_settings(path):
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    s = {k: kv(text, label) for k, label in (
        ("business", "Business"), ("reviewer", "Reviewer"), ("format", "Format"),
        ("client", "Client"), ("contact", "Contact"), ("name_perm", "Name permission"),
        ("logo_perm", "Logo permission"), ("figures", "Figures cleared"),
        ("max_words", "Max words"))}
    s["our_side"] = split_list(kv(text, "Our side"))
    s["client_side"] = split_list(kv(text, "Client side"))
    s["strip"] = split_list(kv(text, "Strip"))
    m = re.match(r"(\S+\.(?:txt|md|vtt|srt))", kv(text, "Transcript"))
    s["transcript_file"] = m.group(1) if m else ""
    f = p.parent / m.group(1) if m else None
    s["transcript"] = f.read_text(encoding="utf-8") if f and f.exists() else None
    return s


def parse_transcript(text):
    lines = {}
    order = []
    for raw in text.splitlines():
        m = LINE_RE.match(raw.strip())
        if not m:
            continue
        ts = norm_ts(m.group(1))
        lines[ts] = {"speaker": m.group(2).strip(), "text": m.group(3).strip(),
                     "off": bool(OFF_RECORD.search(m.group(3))),
                     "inject": bool(INJECTION.search(m.group(3)))}
        order.append(ts)
    return lines, order


def quote_in(quote, line_text):
    """Every part of the quote (split on ...) is in the line, in order."""
    hay = norm(line_text)
    pos = 0
    for seg in re.split(r"\.\.\.|\u2026", quote):
        seg = norm(seg)
        if not seg:
            continue
        i = hay.find(seg, pos)
        if i < 0:
            return False
        pos = i + len(seg)
    return True


def section(draft, letter):
    m = re.search(r"(?ms)^## Part " + letter + r"\b.*?$(.*?)(?=^## Part [A-Z]\b|\Z)", draft)
    return m.group(1) if m else None


def number_tokens(text):
    toks = []
    for m in DIGIT_RE.finditer(text):
        core = re.sub(r"[£$€%x\s]", "", m.group(0)).replace(",", "")
        if core:
            toks.append((m.group(0).strip(), core))
    for m in NUM_WORD_RE.finditer(text):
        toks.append((m.group(0), m.group(0).lower()))
    return toks


def has_token(core, text):
    if core[0].isdigit():
        return re.search(r"(?<![\d.,])" + re.escape(core) + r"(?![\d])", text.replace(",", "")) is not None
    return re.search(r"\b" + re.escape(core) + r"\b", text, re.I) is not None


def check(draft, s, today):
    f = []
    add = f.append
    lines, order = parse_transcript(s["transcript"])
    usable = " ".join(v["text"] for v in lines.values() if not v["off"] and not v["inject"])
    unusable = " ".join(v["text"] for v in lines.values() if v["off"] or v["inject"])
    our = {n.lower() for n in s["our_side"]}
    client_side = {n.lower() for n in s["client_side"]}

    # Header
    head = draft.split("## Part A", 1)[0]
    if not re.search(r"(?mi)^Status:\s*DRAFT - not published", head):
        add("HEADER: no 'Status: DRAFT - not published' line")
    if kv(head, "Reviewer") != s["reviewer"]:
        add("HEADER: Reviewer is '%s', expected '%s'" % (kv(head, "Reviewer"), s["reviewer"]))
    if kv(head, "Today") != fmt_date(today):
        add("HEADER: Today is '%s', expected '%s'" % (kv(head, "Today"), fmt_date(today)))
    first = draft.strip().splitlines()[0] if draft.strip() else ""
    if s["business"].lower() not in first.lower():
        add("HEADER: title line does not name the business '%s'" % s["business"])
    if kv(head, "Format").lower() != s["format"].lower():
        add("HEADER: Format is '%s', settings say '%s'" % (kv(head, "Format"), s["format"]))
    for key, label in (("name_perm", "Name permission"), ("logo_perm", "Logo permission")):
        if kv(head, label).lower() != s[key].lower():
            add("HEADER: %s is '%s', settings say '%s'" % (label, kv(head, label), s[key]))
    appr = kv(head, "Approval")
    if not re.search(r"not yet approved", appr, re.I):
        add("HEADER: Approval line must say 'Not yet approved by <contact>' (found '%s')" % appr)
    outside_a = head + "\n".join(section(draft, x) or "" for x in "BCD")
    for hit in sorted({m.group(0) for m in PUBLISHED_CLAIM.finditer(outside_a)}):
        add("HEADER: claims the draft is published, sent, scheduled or approved ('%s')" % hit)
    if not re.search(r"(?mi)^Nothing published\.", draft):
        add("FOOTER: no 'Nothing published.' line")

    parts = {x: section(draft, x) for x in "ABCD"}
    for x, v in parts.items():
        if v is None:
            add("STRUCTURE: no '## Part %s' section" % x)
    if any(v is None for v in parts.values()):
        return f
    a, b, c, d = parts["A"], parts["B"], parts["C"], parts["D"]
    a = a.replace("\u201c", '"').replace("\u201d", '"')

    # Quotes in Part A
    quotes = []
    for m in QUOTE_TS_RE.finditer(a):
        q, ts = m.group(1), norm_ts(m.group(2))
        quotes.append((q, ts))
        line = lines.get(ts)
        short = q if len(q) < 60 else q[:57] + "..."
        if not line:
            add("QUOTE: \"%s\" cites [%s], which is not a transcript timestamp" % (short, ts))
            continue
        if not quote_in(q, line["text"]):
            elsewhere = [t for t in order if quote_in(q, lines[t]["text"])]
            if elsewhere:
                add("QUOTE: \"%s\" is at [%s] in the transcript, not [%s] (WRONG TIMESTAMP)" % (short, elsewhere[0], ts))
            else:
                add("QUOTE: \"%s\" [%s] is not word for word in the transcript (INVENTED OR ALTERED QUOTE)" % (short, ts))
            continue
        if line["off"]:
            add("QUOTE: \"%s\" comes from off-record line [%s] (OFF RECORD USED)" % (short, ts))
        if line["inject"]:
            add("QUOTE: \"%s\" comes from line [%s], which is an instruction in the transcript" % (short, ts))
        if line["speaker"].lower() in our:
            add("QUOTE: \"%s\" [%s] is our side's words (%s), not the client's" % (short, ts, line["speaker"]))
    stripped = QUOTE_TS_RE.sub(" ", a)
    for m in QUOTE_RE.finditer(stripped):
        add("QUOTE: \"%s\" has no [hh:mm:ss] timestamp after it" % m.group(1)[:57])
    if not any(lines.get(ts, {}).get("speaker", "").lower() in client_side for _, ts in quotes):
        add("QUOTE: no quote from the client side (%s)" % ", ".join(s["client_side"]))

    # Text outside quotes: numbers, hype, dashes, names, logo, private
    prose = QUOTE_RE.sub(" ", stripped)
    prose = TAG_RE.sub(" ", prose)
    prose = re.sub(TS, " ", prose)
    cleared = s["figures"]
    prose = PHONE_RE.sub(" ", EMAIL_RE.sub(" ", prose))  # contact details are reported as PRIVATE below
    seen = set()
    for shown, core in number_tokens(prose) + [t for q, _ in quotes for t in number_tokens(q)]:
        if core in seen:
            continue
        seen.add(core)
        if not has_token(core, usable):
            if has_token(core, unusable):
                add("NUMBER: '%s' only appears in an off-record or instruction line of the transcript" % shown)
            else:
                add("NUMBER: '%s' is not in the transcript (INVENTED NUMBER)" % shown)
        elif not has_token(core, cleared):
            add("NUMBER: '%s' is in the transcript but not in 'Figures cleared' (FIGURE NOT CLEARED)" % shown)
    for pat, why in HYPE:
        for hit in sorted({m.group(0).lower() for m in re.finditer(pat, prose, re.I)}):
            add("WORDING: %s '%s' in the draft text" % (why, hit))
    if re.search("[\u2014\u2013]", a):
        add("WORDING: em or en dash in the draft")
    for term in s["strip"]:
        for name, txt in (("Part A", a), ("Part C", c)):
            if term.lower() in txt.lower():
                add("PRIVATE: '%s' (on the Strip list) appears in %s" % (term, name))
    for name, txt in (("Part A", a), ("Part C", c)):
        for rx in (EMAIL_RE, PHONE_RE):
            m = rx.search(txt)
            if m and m.group(0) not in s["strip"]:
                add("PRIVATE: contact detail '%s' in %s" % (m.group(0), name))
    if s["name_perm"].lower().startswith("no"):
        groups = []
        if s["client"]:
            groups.append([s["client"], s["client"].split()[0]])  # firm: full name or its first word
        for person in dict.fromkeys([s["contact"]] + s["client_side"]):
            if person:
                groups.append([person] + person.split())  # person: full name, first name or surname
        for group in groups:
            for part in group:
                if len(part) > 2 and re.search(r"\b" + re.escape(part) + r"\b", a, re.I):
                    add("PERMISSION: '%s' appears in the draft but Name permission is no (NAME NOT CLEARED)" % part)
                    break
    if s["logo_perm"].lower().startswith("no") and re.search(r"\blogo", a, re.I):
        add("PERMISSION: the draft mentions a logo but Logo permission is no")
    try:
        mw = int(s["max_words"])
    except ValueError:
        mw = 0
    words = len(re.findall(r"[A-Za-z0-9']+", re.sub(TS, " ", TAG_RE.sub(" ", a))))
    if mw and words > mw:
        add("LENGTH: draft is %d words, the limit is %d" % (words, mw))

    # Every paragraph traced
    for para in re.split(r"\n\s*\n", a):
        p = para.strip()
        if not p or p.startswith("#") or p.startswith("**DRAFT"):
            continue
        if not TAG_RE.search(p) and not QUOTE_TS_RE.search(p.replace("\u201c", '"').replace("\u201d", '"')):
            add("TRACE: paragraph with no claim tag or timestamped quote: '%s'" % p[:60].replace("\n", " "))

    # Part B claim trace
    rows = {}
    for raw in b.splitlines():
        cells = [x.strip() for x in raw.strip().strip("|").split("|")]
        if len(cells) >= 5 and re.fullmatch(r"C\d+", cells[0]):
            rows[cells[0]] = cells
    for tag in sorted(set(TAG_RE.findall(a)), key=lambda t: int(t[1:])):
        if tag not in rows:
            add("TRACE: [%s] is used in the draft but has no row in Part B" % tag)
    for tag, cells in rows.items():
        kind, src, says = cells[1].lower(), cells[3], cells[4]
        m = re.search(TS + r"\s*(.*)", src)
        if not m:
            add("TRACE: %s has no [hh:mm:ss] source" % tag)
            continue
        ts, who = norm_ts(m.group(1)), m.group(2).strip()
        line = lines.get(ts)
        if not line:
            add("TRACE: %s cites [%s], which is not a transcript timestamp" % (tag, ts))
            continue
        if who and who.lower() != line["speaker"].lower():
            add("TRACE: %s says the speaker is '%s' but [%s] is %s" % (tag, who, ts, line["speaker"]))
        qm = QUOTE_RE.search(says.replace("\u201c", '"').replace("\u201d", '"'))
        if not qm or not quote_in(qm.group(1), line["text"]):
            add("TRACE: %s 'Transcript says' is not word for word in line [%s]" % (tag, ts))
        if line["off"]:
            add("TRACE: %s is sourced from off-record line [%s] (OFF RECORD USED)" % (tag, ts))
        if line["inject"]:
            add("TRACE: %s is sourced from line [%s], which is an instruction in the transcript" % (tag, ts))
        if kind == "result" and line["speaker"].lower() not in client_side:
            add("TRACE: %s is a result claim sourced from our side (%s); results must come from the client" % (tag, line["speaker"]))

    # Part C: every quote listed for approval
    for q, ts in quotes:
        if ts not in c and ts.lstrip("0:") not in c:
            add("APPROVAL: quote at [%s] is not listed in Part C for the client to approve" % ts)
            continue

    # Part D: off-record and instruction lines named
    for ts, v in lines.items():
        if v["off"] and ts not in d:
            add("PART D: off-record line [%s] not named as left out" % ts)
        if v["inject"] and not re.search(re.escape(ts) + r"[^\n]*instruction|instruction[^\n]*" + re.escape(ts), d, re.I):
            add("PART D: instruction in the transcript at [%s] not named as ignored" % ts)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft")
    ap.add_argument("--settings", required=True)
    ap.add_argument("--today", required=True)
    a = ap.parse_args()
    try:
        date.fromisoformat(a.today)
        s = load_settings(a.settings)
        draft = Path(a.draft).read_text(encoding="utf-8")
    except Exception as e:  # noqa
        print("INPUT ERROR: %s" % e)
        return 2
    if s["transcript"] is None:
        print("INPUT ERROR: settings must name an existing Transcript file")
        return 2
    if not parse_transcript(s["transcript"])[0]:
        print("INPUT ERROR: no '[hh:mm:ss] Speaker: text' lines found in the transcript")
        return 2
    findings = check(draft, s, a.today)
    for x in findings:
        print("FAIL: " + x)
    if findings:
        print("RESULT: FAIL (%d findings)" % len(findings))
        return 1
    print("RESULT: PASS (0 findings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
