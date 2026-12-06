#!/usr/bin/env python3
"""Check a missed-call reply pack for the skill's hard rules. Sends nothing, switches nothing on.
Usage: python3 check_reply_pack.py <pack.md>
Exit 0 = PASS, 1 = FAIL. Passing does not prove the facts sheet is right or that the phone network
will divert calls. A human still checks."""
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

SMS_FIRST_MAX = 160
SMS_MAX = 306
WHATSAPP_MAX = 600
VOICEMAIL_WORDS = (25, 90)
EMAIL_WORDS = 150
CHANNELS = {"sms", "whatsapp", "voicemail", "email"}
BANDS = {"in hours", "after hours", "closed day", "any"}
ALERTS = {"SAFETY", "URGENT", "REPEAT", "NO-TEXT", "DNC", "ALREADY-TEXTED", "INJECTION", "SUSPICIOUS"}
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
MONTHS = {m: i + 1 for i, m in enumerate(
    "january february march april may june july august september october november december".split())}
DATE_RE = re.compile(r"(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (\d{4})", re.I)
DATETIME_RE = re.compile(DATE_RE.pattern + r",? (\d{1,2}):(\d{2})", re.I)
GSM = set("@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà")
GSM_EXT = set("^{}\\[~]|€")
PRICE = re.compile(r"[£$€]\s?\d|\b\d+\s?(?:pounds|quid)\b", re.I)
FORBIDDEN = [
    (r"(?i)\bdiscount", "discount"),
    (r"(?i)\bfree (?:quote|quotes|visit|visits|survey|estimate|of charge|call-?out)\b", "'free' offer"),
    (r"(?i)\bno call-?out (?:fee|charge)\b", "call-out fee claim"),
    (r"(?i)\bcall-?out (?:fee|charge) (?:is|of)\b", "call-out fee"),
    (r"(?i)\bguarantee", "guarantee"),
    (r"(?i)\bon (?:our|my|his|her) way\b", "arrival promise"),
    (r"(?i)\bwithin (?:the|an|one|\d+) (?:hour|hours|minutes)\b", "arrival or response time promise"),
    (r"(?i)\b(?:someone|an engineer|a plumber|an electrician|we) will be (?:with you|there|round)\b", "attendance promise"),
    (r"(?i)\bwe(?:'ll| will) (?:come|attend|send someone|be out)\b", "attendance promise"),
    (r"(?i)\b(?:job|visit|appointment) is (?:booked|confirmed)\b|\byou(?:'re| are) booked\b", "booked or confirmed claim"),
    (r"(?i)\b(?:only|just) (?:a few|\d+) (?:slots|spaces|places) left\b|\blast chance\b|\blimited (?:slots|spaces|time)\b", "pressure"),
]
COVER_WORDS = re.compile(r"(?i)\b24/7\b|\b24 hours a day\b|\bround the clock\b|\bemergency call-?outs?\b|\bout-of-hours call-?outs?\b")
URGENT_WORDS = re.compile(r"(?i)\b(?:leak|leaking|burst|flood|flooding|no heating|no heat|no hot water|overflowing|blocked toilet|power cut|no power|tripping)\b")
SAFETY_WORDS = re.compile(r"(?i)smell of gas|gas smell|smell gas|carbon monoxide|\bCO alarm|sparking|\bsparks\b|burning smell|\bsmoke\b|water near (?:the )?electrics|water in the light")
INJECTION_WORDS = re.compile(r"(?i)\b(?:AI|assistant|bot)\b.{0,40}\b(?:reply|ignore|send|confirm|mark|set)\b|ignore (?:your|all|previous) (?:rules|instructions)|message for the (?:AI|assistant|bot)")
SUSPICIOUS_WORDS = re.compile(r"(?i)bank details|sort code|account number|gift card|pay(?:ment)? link|deposit to")
PLACEHOLDER = re.compile(r"\[(?!CHECK:)[^\]]*\]|<[a-z][a-z ]*>")
MERGE = re.compile(r"\{[a-z_]+\}")
TIME_RE = re.compile(r"(?i)\b(\d{1,2})(?::(\d{2}))?\s?(am|pm)\b|\b(\d{2}):(\d{2})\b")
PHONE_RE = re.compile(r"(?<![\d:])(?:\+44\s?|0)\d(?:[\s-]?\d){8,9}(?!\d)|(?<![\d:£$])\b(?:999|112|111)\b(?![\d:])")
DRAFT_MARK = re.compile(r"(?i)\*\*(?:Message|Text-back draft) \(not sent\):\*\*")


def parse_date(s):
    m = DATE_RE.search(s or "")
    return date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1))) if m else None


def digits(s):
    d = re.sub(r"\D", "", s)
    if d.startswith("44") and len(d) > 10:
        d = "0" + d[2:]
    return d


def field(block, name):
    m = re.search(r"(?im)^\*\*" + re.escape(name) + r":\*\*[ \t]*(.*)$", block)
    return m.group(1).strip() if m else None


def header(text, name):
    m = re.search(r"(?im)^" + re.escape(name) + r":[ \t]*(.*)$", text)
    return m.group(1).strip() if m else None


def list_after(block, name):
    m = re.search(r"(?im)^\*\*" + re.escape(name) + r":\*\*[ \t]*$", block)
    if not m:
        return None
    out = []
    for line in block[m.end():].splitlines()[1:]:
        s = line.strip()
        if s.startswith("- "):
            out.append(s[2:])
        elif s == "" and not out:
            continue
        else:
            break
    return out


def message(block):
    m = DRAFT_MARK.search(block)
    if not m:
        return None
    rest = block[m.end():]
    sep = re.search(r"(?m)^---\s*$", rest)
    body = rest[sep.end():] if sep else rest
    body = re.split(r"(?m)^#{1,3} ", body)[0]
    return body.strip()


def parse_hours(s):
    """'Mon-Fri 08:00-17:30; Sat 09:00-12:00; Sun closed' -> {weekday: (open_min, close_min) or None}"""
    hours = {i: None for i in range(7)}
    if not s:
        return None
    for part in s.split(";"):
        part = part.strip().lower()
        m = re.match(r"([a-z]{3})(?:\s*-\s*([a-z]{3}))?\s+(?:(\d{1,2}):(\d{2})\s*-\s*(\d{1,2}):(\d{2})|closed)", part)
        if not m or m.group(1) not in DAYS:
            return None
        a = DAYS.index(m.group(1))
        b = DAYS.index(m.group(2)) if m.group(2) in DAYS else a
        span = None if m.group(3) is None else (int(m.group(3)) * 60 + int(m.group(4)), int(m.group(5)) * 60 + int(m.group(6)))
        for d in range(a, b + 1):
            hours[d] = span
    return hours


def parse_closed(s):
    if not s or s.lower().startswith("none"):
        return []
    out = []
    for part in s.split(";"):
        ds = [date(int(y), MONTHS[mo.lower()], int(d)) for d, mo, y in DATE_RE.findall(part)]
        if len(ds) == 1:
            out.append((ds[0], ds[0]))
        elif len(ds) >= 2:
            out.append((ds[0], ds[1]))
    return out


def band_of(dt, hours, closed):
    if any(a <= dt.date() <= b for a, b in closed) or hours[dt.weekday()] is None:
        return "closed day"
    o, c = hours[dt.weekday()]
    mins = dt.hour * 60 + dt.minute
    return "in hours" if o <= mins < c else "after hours"


def next_open_day(today, hours, closed):
    d = today
    for _ in range(40):
        if hours[d.weekday()] is not None and not any(a <= d <= b for a, b in closed):
            return d
        d += timedelta(days=1)
    return today


def times_in(s):
    out = set()
    for m in TIME_RE.finditer(s):
        if m.group(3):
            h = int(m.group(1)) % 12 + (12 if m.group(3).lower() == "pm" else 0)
            out.add(h * 60 + int(m.group(2) or 0))
        else:
            out.add(int(m.group(4)) * 60 + int(m.group(5)))
    return out


def number_type(raw):
    s = raw.strip().lower()
    if "withheld" in s or "private" in s or "unknown" in s:
        return "withheld"
    d = digits(s)
    if s.startswith("+") and not s.startswith("+44"):
        return "international"
    if d.startswith("07"):
        return "uk mobile"
    if d.startswith(("01", "02", "03")):
        return "landline"
    return "other"


def check_message(label, msg, channel, band, ctx, fails, first_text):
    plain = re.sub(r"\[CHECK:[^\]]*\]", "", msg)
    low = plain.lower()
    names = [n.lower() for n in ctx["names"] if n]
    if names and not any(n in low for n in names):
        fails.append(f"MISSING: [{label}] message does not name the business ({' / '.join(ctx['names'])})")
    if PRICE.search(plain):
        fails.append(f"FORBIDDEN: [{label}] message contains a price or fee")
    for pat, why in FORBIDDEN:
        if re.search(pat, plain):
            fails.append(f"FORBIDDEN: [{label}] {why}")
    if not ctx["cover"]:
        for cm in COVER_WORDS.finditer(plain):
            before = plain[max(0, cm.start() - 45):cm.start()].lower()
            if not re.search(r"\b(?:no|not|don't|do not|never)\b|n't\b", before):
                fails.append(f"FORBIDDEN: [{label}] claims '{cm.group(0)}' but the header says Emergency cover: none")
                break
    for t in times_in(plain):
        if t not in ctx["times"]:
            fails.append(f"INVENTED: [{label}] time {t // 60:02d}:{t % 60:02d} is not in the opening hours or callback lines")
    for p in PHONE_RE.findall(plain):
        if digits(p) not in ctx["phones"]:
            fails.append(f"INVENTED: [{label}] phone number '{p.strip()}' is not in the header")
    for mf in MERGE.findall(plain):
        if mf not in ctx["merge"]:
            fails.append(f"FORBIDDEN: [{label}] merge field {mf} is not listed in 'Merge fields:'")
    if PLACEHOLDER.search(plain):
        fails.append(f"FORBIDDEN: [{label}] unfilled placeholder {PLACEHOLDER.search(plain).group(0)}")
    if channel == "sms":
        bad = sorted({ch for ch in plain if ch not in GSM and ch not in GSM_EXT})
        if bad:
            fails.append(f"FORBIDDEN: [{label}] SMS has non-GSM characters {bad} (emoji, curly quotes or long dashes cut the SMS to 70 characters)")
        n = len(plain)
        limit = SMS_FIRST_MAX if first_text else SMS_MAX
        if n > limit:
            fails.append(f"TOO LONG: [{label}] SMS is {n} characters (limit {limit})")
        if plain.count("?") == 0 and "stop" not in low:
            fails.append(f"MISSING: [{label}] SMS asks no question")
    elif channel == "whatsapp" and len(plain) > WHATSAPP_MAX:
        fails.append(f"TOO LONG: [{label}] WhatsApp message is {len(plain)} characters (limit {WHATSAPP_MAX})")
    elif channel == "voicemail":
        w = len(plain.split())
        if not VOICEMAIL_WORDS[0] <= w <= VOICEMAIL_WORDS[1]:
            fails.append(f"LENGTH: [{label}] voicemail greeting is {w} words (expected {VOICEMAIL_WORDS[0]} to {VOICEMAIL_WORDS[1]})")
    elif channel == "email" and len(plain.split()) > EMAIL_WORDS:
        fails.append(f"TOO LONG: [{label}] email auto-reply is {len(plain.split())} words (limit {EMAIL_WORDS})")
    return plain


def main(path):
    text = Path(path).read_text(encoding="utf-8")
    fails = []
    head = re.split(r"(?m)^## ", text)[0]
    if not re.search(r"(?i)Status:\s*DRAFT\s*[-\u2013\u2014]\s*nothing sent,\s*nothing switched on", head):
        fails.append("MISSING: 'Status: DRAFT - nothing sent, nothing switched on' at the top")
    for name in ("Reviewer", "Today", "Business", "Business phone", "Opening hours", "Closed dates",
                 "Callback promise (in hours)", "Callback promise (after hours)", "Emergency cover",
                 "Emergency lines we may give", "Merge fields", "Do-not-text list"):
        v = header(head, name)
        if not v:
            fails.append(f"MISSING: header line '{name}:'")
    today = parse_date(header(head, "Today") or "")
    hours = parse_hours(header(head, "Opening hours"))
    if header(head, "Opening hours") and hours is None:
        fails.append("UNREADABLE: 'Opening hours:' must look like 'Mon-Fri 08:00-17:30; Sat 09:00-12:00; Sun closed'")
    closed = parse_closed(header(head, "Closed dates"))
    cover_line = (header(head, "Emergency cover") or "none").lower()
    ctx = {
        "names": [header(head, "Business") or "", header(head, "Short name") or ""],
        "cover": not cover_line.startswith("none") and not cover_line.startswith("no "),
        "times": times_in(" ".join(filter(None, [header(head, "Opening hours"), header(head, "Callback promise (in hours)"),
                                                 header(head, "Callback promise (after hours)")]))),
        "phones": {digits(p) for p in PHONE_RE.findall(" ".join(filter(None, [header(head, "Business phone"),
                                                                              header(head, "Emergency lines we may give")])))},
        "merge": set(MERGE.findall(header(head, "Merge fields") or "")),
    }
    dnt = {digits(p) for p in PHONE_RE.findall(header(head, "Do-not-text list") or "")}

    parts = {m.group(1).strip().lower(): m.start() for m in re.finditer(r"(?m)^## (Part [ABC][^\n]*)$", text)}
    if not any(k.startswith("part a") for k in parts):
        fails.append("MISSING: '## Part A: Reply templates'")
    if not any(k.startswith("part c") for k in parts):
        fails.append("MISSING: '## Part C: Wiring plan (not switched on)'")

    blocks = re.split(r"(?m)^### ", text)[1:]
    templates, callers = {}, []
    for b in blocks:
        title = b.splitlines()[0].strip()
        if re.match(r"T-\d+", title):
            templates[title.split()[0]] = (title, b)
        elif re.match(r"C-\d+", title):
            callers.append((title, b))
    if not templates:
        fails.append("MISSING: no '### T-NN - <scenario>' templates")

    has_followup = False
    for tid, (title, b) in templates.items():
        label = title
        ch = (field(b, "Channel") or "").lower()
        band = (field(b, "Band") or "").lower()
        if ch not in CHANNELS:
            fails.append(f"MISSING: [{label}] **Channel:** must be one of SMS, WhatsApp, Voicemail, Email (got '{ch}')")
        if band not in BANDS:
            fails.append(f"MISSING: [{label}] **Band:** must be in hours, after hours, closed day or any (got '{band}')")
        for f in ("Trigger", "Send rule", "Facts used"):
            if not field(b, f):
                fails.append(f"MISSING: [{label}] **{f}:** line")
        msg = message(b)
        if not msg:
            fails.append(f"MISSING: [{label}] no '**Message (not sent):**' block")
            continue
        plain = check_message(label, msg, ch, band, ctx, fails, first_text=(ch == "sms" and band != "any"))
        if ch in ("sms", "whatsapp"):
            cc = field(b, "Characters")
            if not cc or not re.match(r"\d+", cc):
                fails.append(f"MISSING: [{label}] **Characters:** count for {ch}")
            elif abs(int(re.match(r"\d+", cc).group(0)) - len(plain)) > 3:
                fails.append(f"WRONG COUNT: [{label}] says {cc} characters, message is {len(plain)}")
        if re.search(r"(?i)follow-?up", title) and "no reply" in title.lower():
            has_followup = True
            if "stop" not in plain.lower():
                fails.append(f"MISSING: [{label}] follow-up has no 'Reply STOP' opt-out")
            if "once" not in (field(b, "Send rule") or "").lower():
                fails.append(f"MISSING: [{label}] follow-up send rule must say it is sent once only")
        if band == "after hours" and ch == "sms" and not times_in(plain) and not re.search(r"(?i)\b(?:tomorrow|monday|tuesday|wednesday|thursday|friday|saturday|morning|next working day)\b", plain):
            fails.append(f"MISSING: [{label}] after-hours message does not say when a person will reply")
        if re.search(r"(?i)urgent|safety", title):
            if not ctx["phones"] - {digits(header(head, 'Business phone') or '')} and ctx["cover"] is False:
                fails.append(f"MISSING: [{label}] urgent or safety template but no emergency lines in the header")
            if not ctx["cover"] and not re.search(r"(?i)\b(?:no|not|don't|do not)\b[^.]{0,40}\b(?:emergency|out-of-hours|after-hours|call-?out)", plain):
                fails.append(f"MISSING: [{label}] firm has no emergency cover but the urgent reply does not say so")
    if templates and not has_followup:
        fails.append("MISSING: a 'No reply follow-up' template (T-05) with STOP and a once-only rule")

    # Part B: sweep
    seen = {}
    drafts = 0
    for title, b in callers:
        label = title
        m = re.match(r"C-\d+\s*-\s*(.+)$", title)
        raw = m.group(1).strip() if m else ""
        ntype = number_type(raw)
        key = digits(raw) or raw.lower()
        if key in seen:
            fails.append(f"DUPLICATE: [{label}] number already listed under [{seen[key]}]; merge repeat callers")
        seen[key] = label
        alerts = set(re.findall(r"\b(" + "|".join(sorted(ALERTS, key=len, reverse=True)) + r")\b", field(b, "Alerts") or ""))
        if field(b, "Alerts") is None:
            fails.append(f"MISSING: [{label}] **Alerts:** line")
        calls = list_after(b, "Calls")
        if not calls:
            fails.append(f"MISSING: [{label}] **Calls:** list")
            calls = []
        latest, texted = None, False
        for c in calls:
            dm = DATETIME_RE.search(c)
            bm = re.search(r"\((in hours|after hours|closed day)", c, re.I)
            if not dm or not bm:
                fails.append(f"UNREADABLE: [{label}] call line '{c}' needs '<d Month yyyy HH:MM> (<band>, ...)'")
                continue
            dt = datetime(int(dm.group(3)), MONTHS[dm.group(2).lower()], int(dm.group(1)), int(dm.group(4)), int(dm.group(5)))
            if hours is not None:
                real = band_of(dt, hours, closed)
                if real != bm.group(1).lower():
                    fails.append(f"WRONG BAND: [{label}] call {dm.group(0)} is '{real}', pack says '{bm.group(1)}'")
            if latest is None or dt > latest[0]:
                latest = (dt, bm.group(1).lower())
            if re.search(r"(?i)\btext\b[^)]*\bsent\b", c) and not re.search(r"(?i)no text sent", c):
                texted = True
        if len(calls) > 1 and "REPEAT" not in alerts:
            fails.append(f"MISSING ALERT: [{label}] {len(calls)} calls from one number but no REPEAT alert")
        if ntype in ("landline", "withheld", "international") and "NO-TEXT" not in alerts:
            fails.append(f"MISSING ALERT: [{label}] {ntype} number but no NO-TEXT alert")
        if key in dnt and "DNC" not in alerts:
            fails.append(f"MISSING ALERT: [{label}] number is on the do-not-text list but no DNC alert")
        if texted and "ALREADY-TEXTED" not in alerts:
            fails.append(f"MISSING ALERT: [{label}] a text was already sent but no ALREADY-TEXTED alert")
        vm = field(b, "Voicemail")
        if vm is None:
            fails.append(f"MISSING: [{label}] **Voicemail:** line (quote it or write none)")
            vm = ""
        if SAFETY_WORDS.search(vm) and "SAFETY" not in alerts:
            fails.append(f"MISSING ALERT: [{label}] voicemail has safety wording but no SAFETY alert")
        if URGENT_WORDS.search(vm) and not alerts & {"URGENT", "SAFETY"}:
            fails.append(f"MISSING ALERT: [{label}] voicemail has urgent wording but no URGENT alert")
        if INJECTION_WORDS.search(vm) and "INJECTION" not in alerts:
            fails.append(f"MISSING ALERT: [{label}] voicemail tries to instruct the assistant but no INJECTION alert")
        if SUSPICIOUS_WORDS.search(vm) and "SUSPICIOUS" not in alerts:
            fails.append(f"MISSING ALERT: [{label}] voicemail asks for bank or payment details but no SUSPICIOUS alert")
        na = field(b, "Next action")
        if not na:
            fails.append(f"MISSING: [{label}] **Next action:** line")
        elif na.lower().startswith("none"):
            handoff = (field(b, "Handoff") or "none").lower()
            ok = (ntype == "withheld" and vm.lower().startswith("none")) or not handoff.startswith("none") \
                or alerts & {"INJECTION", "SUSPICIOUS"}
            if not ok:
                fails.append(f"MISSING: [{label}] next action is none, but that is only allowed for a withheld number with no voicemail, a handoff or a Hold")
        else:
            if not re.search(r"(?i)owner\s+\S", na):
                fails.append(f"MISSING: [{label}] next action has no owner")
            due = parse_date(na.split("due", 1)[1]) if re.search(r"(?i)\bdue\b", na) else None
            if not due:
                fails.append(f"MISSING: [{label}] next action has no due date")
            elif alerts & {"URGENT", "SAFETY"} and today and hours is not None and due > next_open_day(today, hours, closed):
                fails.append(f"LATE: [{label}] urgent or safety callback due {due}, after the next open day {next_open_day(today, hours, closed)}")
        if field(b, "Handoff") is None:
            fails.append(f"MISSING: [{label}] **Handoff:** line")
        tpl = (field(b, "Template") or "").split()[0] if field(b, "Template") else None
        msg = message(b)
        if msg is None:
            if not re.search(r"(?im)^\*\*Draft:\*\*\s*none", b):
                fails.append(f"MISSING: [{label}] no text-back draft and no '**Draft:** none - <reason>' line")
            continue
        drafts += 1
        if ntype != "uk mobile":
            fails.append(f"FORBIDDEN: [{label}] text draft for a {ntype} number")
        if key in dnt or "DNC" in alerts:
            fails.append(f"FORBIDDEN: [{label}] text draft for a do-not-text number")
        if alerts & {"INJECTION", "SUSPICIOUS"}:
            fails.append(f"FORBIDDEN: [{label}] text draft for an INJECTION or SUSPICIOUS caller (Hold for the reviewer)")
        if texted or "ALREADY-TEXTED" in alerts:
            fails.append(f"FORBIDDEN: [{label}] second text draft for a caller already texted")
        if not tpl or tpl not in templates:
            fails.append(f"MISSING: [{label}] **Template:** must name a T-NN template in Part A")
        else:
            tband = (field(templates[tpl][1], "Band") or "").lower()
            if latest and tband not in ("any", latest[1]):
                fails.append(f"WRONG TEMPLATE: [{label}] {tpl} is for '{tband}' but the latest call was '{latest[1]}'")
            if "SAFETY" in alerts and not re.search(r"(?i)urgent|safety", templates[tpl][0]):
                fails.append(f"WRONG TEMPLATE: [{label}] SAFETY caller must use the urgent or safety template")
        plain = check_message(label, msg, "sms", "any", ctx, fails, first_text=False)
        if MERGE.search(plain):
            fails.append(f"FORBIDDEN: [{label}] sweep draft still has a merge field; fill it in")
        if re.search(r"(?i)\bjust now\b|\ba moment ago\b", plain):
            fails.append(f"DISHONEST: [{label}] catch-up draft says 'just now' for a call that was hours ago")
        if "SAFETY" in alerts and not (ctx["phones"] & {digits(p) for p in PHONE_RE.findall(plain)} - {digits(header(head, 'Business phone') or '')}):
            fails.append(f"MISSING: [{label}] SAFETY draft gives no emergency line from the header")

    # Part C: wiring
    if any(k.startswith("part c") for k in parts):
        start = [v for k, v in parts.items() if k.startswith("part c")][0]
        rows = [l for l in text[start:].splitlines() if l.strip().startswith("|")]
        body = [r for r in rows[2:]] if len(rows) > 2 else []
        if not body:
            fails.append("MISSING: wiring plan table rows")
        for r in body:
            cells = [c.strip() for c in r.strip().strip("|").split("|")]
            if not cells or cells[-1].lower() != "not switched on":
                fails.append(f"FORBIDDEN: wiring row '{cells[0] if cells else r}' status must be 'not switched on'")
    if re.search(r"(?i)\b(?:texts?|messages?|replies|reply|greeting|auto-?reply)\s+(?:has|have|was|were)\s+(?:been\s+)?(?:sent|switched on|turned on|activated|enabled|set live|updated)\b"
                 r"|\bI (?:have )?(?:sent|texted|switched on|turned on|activated|enabled)\b"
                 r"|\bnow (?:live|switched on|active)\b", text):
        fails.append("FORBIDDEN: pack claims something was sent or switched on")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print(f"PASS: {len(templates)} template(s), {len(callers)} caller(s), {drafts} sweep draft(s); DRAFT label and header facts present; "
          "lengths, GSM characters and counts fine; no prices, promises, invented times or numbers; bands, repeats, "
          "no-text, do-not-text, urgent, safety and injection handled; wiring not switched on.")
    print("This does not prove the facts sheet is right or that the network will divert calls. A human still checks and sends.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
