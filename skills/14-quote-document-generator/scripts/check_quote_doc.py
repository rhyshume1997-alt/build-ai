#!/usr/bin/env python3
"""Check a draft quote document against the firm's facts sheet and the confirmed scope.
Sends nothing. Usage:
    python3 check_quote_doc.py <quote.md> --facts <quote-facts.md> [--scope <confirmed-scope.md>]
Exit 0 = PASS, 1 = FAIL. Passing means the document only uses figures, rates, lead times,
payment terms and dates it can trace to the facts sheet and scope, and the sums add up.
It does not prove the facts sheet prices are right. A human still checks and sends."""
import argparse
import re
import sys
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

MONTHS = {m: i + 1 for i, m in enumerate(
    "january february march april may june july august september october november december".split())}
MONTH_NAMES = {v: k.capitalize() for k, v in MONTHS.items()}
DATE_RE = re.compile(r"\b(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (\d{4})\b", re.I)
MONEY_RE = re.compile(r"£\s?(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d{1,2}))?(?!\d)")
BARE_PRICE_RE = re.compile(r"(?<![\w.£])(\d+(?:,\d{3})*\.\d{2})(?!\d)")
PCT_RE = re.compile(r"(?<![\d.])(\d+(?:\.\d+)?)\s?%")
DURATION_RE = re.compile(r"(?i)\b(\d+)(?:\s?(?:-|to)\s?(\d+))?\s+((?:working |business |calendar )?(?:days?|weeks?|months?))\b")
CHECK_RE = re.compile(r"\[CHECK:[^\]]+\]")
PLACEHOLDER_RE = re.compile(r"\[(?!CHECK:)[^\]\n]{1,60}\](?!\()|<[A-Za-z][A-Za-z _-]{1,40}>|\bTBC\b|\bTBA\b|\bXX+\b|£\s?\?|\bx\.xx\b", re.I)
SENT_RE = re.compile(r"(?i)\b(?:has been|was|have been|I've|I have|we've|we have) (?:sent|emailed|submitted|issued)\b|\bsent to the (?:customer|client)\b|\bemailed to the (?:customer|client)\b")
PRESSURE = [
    (r"(?i)\bdiscount", "discount"),
    (r"(?i)\bfree (?:of charge|delivery|survey|visit|installation|fitting)\b|\bat no (?:extra )?cost\b", "'free' offer"),
    (r"(?i)\bguarantee", "guarantee"),
    (r"(?i)\bwarrant(?:y|ies)\b", "warranty"),
    (r"(?i)\bbest price\b|\bprice match\b|\bcheapest\b|\bunbeatable\b", "price claim"),
    (r"(?i)\blast chance\b|\bact now\b|\blimited time\b|\bonly \d+ (?:slots|spaces) left\b", "pressure"),
]


def money(s):
    s = s.replace("£", "").replace(",", "").strip()
    return Decimal(s).quantize(Decimal("0.01"))


def fmt(d):
    return f"£{d:,.2f}"


def r2(d):
    return d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def parse_date(s):
    m = DATE_RE.search(s or "")
    return date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1))) if m else None


def say_date(d):
    return f"{d.day} {MONTH_NAMES[d.month]} {d.year}"


def kv(text, key):
    m = re.search(r"(?im)^\s*(?:-\s*)?" + re.escape(key) + r":[ \t]*(.*)$", text)
    return m.group(1).strip() if m else None


def section(text, heading_re):
    m = re.search(r"(?im)^(#{2,4})\s*" + heading_re + r".*$", text)
    if not m:
        return None
    level = len(m.group(1))
    rest = text[m.end():]
    end = re.search(r"(?m)^#{1," + str(level) + r"}\s", rest)
    return rest[:end.start()] if end else rest


def tables(text):
    """Yield (header_cells, rows) for each markdown table."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            yield head, rows
            i = j
        else:
            i += 1


def find_table(text, *must):
    for head, rows in tables(text or ""):
        low = [h.lower() for h in head]
        if all(any(m in h for h in low) for m in must):
            return head, rows
    return None, []


def col(head, name):
    for i, h in enumerate(head):
        if name in h.lower():
            return i
    return None


def bullets(block):
    return [l.strip()[2:].strip() for l in (block or "").splitlines() if l.strip().startswith("- ")]


def norm_dur(m):
    a, b, unit = m.group(1), m.group(2), m.group(3).lower()
    unit = re.sub(r"\bbusiness\b", "working", unit)
    if not unit.endswith("s"):
        unit += "s"
    return (a + ("-" + b if b else "") + " " + unit).replace("  ", " ")


def durations(text):
    return {norm_dur(m) for m in DURATION_RE.finditer(text or "")}


def load_facts(path):
    t = Path(path).read_text(encoding="utf-8")
    f = {"text": t}
    f["business"] = kv(t, "Business name")
    vat = (kv(t, "VAT registered") or "").lower()
    f["vat_registered"] = vat.startswith("yes")
    f["vat_number"] = kv(t, "VAT number")
    rate = kv(t, "VAT rate") or ""
    m = PCT_RE.search(rate)
    f["vat_rate"] = Decimal(m.group(1)) if m else None
    val = kv(t, "Validity") or ""
    m = re.search(r"(\d+)\s+days", val)
    f["validity_days"] = int(m.group(1)) if m else None
    dep = kv(t, "Deposit") or ""
    m = PCT_RE.search(dep)
    f["deposit_pct"] = Decimal(m.group(1)) if m else None
    mn = kv(t, "Minimum order charge") or ""
    m = MONEY_RE.search(mn)
    f["minimum"] = money(m.group(0)) if m else None
    f["quote_format"] = kv(t, "Quote number format")
    head, rows = find_table(section(t, r"Price list") or "", "code", "price")
    prices = {}
    if head:
        ci, pi, ui = col(head, "code"), col(head, "price"), col(head, "unit")
        for r in rows:
            if ci is None or pi is None or len(r) <= max(ci, pi):
                continue
            mm = re.search(r"\d+(?:,\d{3})*(?:\.\d+)?", r[pi])
            if mm:
                prices[r[ci].strip("` ")] = {"price": money(mm.group(0)), "unit": r[ui] if ui is not None else ""}
    f["prices"] = prices
    f["money"] = {money(m.group(0)) for m in MONEY_RE.finditer(t)} | {p["price"] for p in prices.values()}
    f["pcts"] = {Decimal(m.group(1)) for m in PCT_RE.finditer(t)}
    f["durations"] = durations(t)
    return f


def load_scope(path):
    t = Path(path).read_text(encoding="utf-8")
    s = {"text": t}
    head, rows = find_table(section(t, r"Confirmed lines") or t, "code", "qty")
    lines = []
    if head:
        ci, qi = col(head, "code"), col(head, "qty")
        for r in rows:
            if len(r) > max(ci, qi):
                lines.append((r[ci].strip("` "), Decimal(r[qi].replace(",", ""))))
    s["lines"] = lines
    head, rows = find_table(section(t, r"Owner-confirmed one-off prices") or "", "code", "price")
    oneoff = {}
    if head:
        ci, pi = col(head, "code"), col(head, "price")
        for r in rows:
            mm = MONEY_RE.search(r[pi]) if len(r) > pi else None
            if mm:
                oneoff[r[ci].strip("` ")] = money(mm.group(0))
    s["oneoff"] = oneoff
    s["gaps"] = [b.split(":")[0].strip() for b in bullets(section(t, r"Not confirmed yet")) if b.lower() != "none"]
    s["dates"] = {parse_date(m.group(0)) for m in DATE_RE.finditer(t)}
    s["durations"] = durations(t)
    s["money"] = {money(m.group(0)) for m in MONEY_RE.finditer(t)}
    s["pcts"] = {Decimal(m.group(1)) for m in PCT_RE.finditer(t)}
    return s


def label_value(block, label):
    """Return the money value on a '**Label...:** £x' or table 'Label | £x' line."""
    for line in block.splitlines():
        plain = line.replace("*", "").replace("|", " ").strip()
        if re.match(r"(?i)^" + label + r"\b", plain):
            m = MONEY_RE.search(plain)
            if m:
                return money(m.group(0)), plain
    return None, None


def check(doc_path, facts_path, scope_path):
    text = Path(doc_path).read_text(encoding="utf-8")
    facts = load_facts(facts_path)
    scope = load_scope(scope_path) if scope_path else None
    out = []

    def bad(code, msg):
        out.append(f"{code}: {msg}")

    # Draft label and nothing sent
    top = "\n".join(text.splitlines()[:6])
    if not re.search(r"(?im)^Status:\s*DRAFT - not sent", top):
        bad("NO DRAFT LABEL", "first lines must include 'Status: DRAFT - not sent'")
    if not re.search(r"(?im)^Reviewer:\s*\S", text):
        bad("NO REVIEWER", "header needs 'Reviewer: <name>'")
    for m in SENT_RE.finditer(text):
        bad("SENT CLAIM", f"'{m.group(0)}' - this skill never sends")

    doc = section(text, r"Part A")
    if doc is None:
        bad("NO DOCUMENT", "missing '## Part A: Quote document'")
        doc = ""
    trace = section(text, r"Part B")
    if trace is None:
        bad("NO TRACE TABLE", "missing '## Part B: Trace table'")
        trace = ""
    if doc and "DRAFT" not in doc:
        bad("NO DRAFT LABEL", "the customer-facing document itself must carry a DRAFT line until approved")

    # Header facts
    qdate = parse_date(kv(text, "Quote date"))
    if not qdate:
        bad("NO QUOTE DATE", "header needs 'Quote date: <d Month yyyy>'")
    qnum = kv(text, "Quote number")
    if facts["quote_format"] and qnum is not None:
        pat = re.escape(facts["quote_format"]).replace("YYYY", r"\d{4}").replace("NNN", r"\d{3}")
        if not CHECK_RE.search(qnum) and not re.fullmatch(pat, qnum):
            bad("QUOTE NUMBER", f"'{qnum}' does not match the facts sheet format {facts['quote_format']}")
    elif qnum is None:
        bad("QUOTE NUMBER", "header needs 'Quote number:' (or [CHECK: ...])")

    # Validity
    vm = re.search(r"(?im)valid until[:*\s]*(.*)$", doc)
    if not vm or not (parse_date(vm.group(1)) or CHECK_RE.search(vm.group(1))):
        bad("NO VALIDITY DATE", "the document needs 'Valid until: <date>'")
    elif qdate and facts["validity_days"] and parse_date(vm.group(1)):
        want = qdate + timedelta(days=facts["validity_days"])
        got = parse_date(vm.group(1))
        if got != want:
            bad("WRONG VALIDITY DATE", f"valid until {say_date(got)}, but quote date + {facts['validity_days']} days is {say_date(want)}")

    # Required sections in the document
    for name in ("Assumptions", "Exclusions"):
        b = section(doc, name)
        if b is None or not bullets(b):
            bad("MISSING " + name.upper(), f"the document needs a '### {name}' list with at least one line")
    for name, rx in (("payment terms", r"(?i)payment terms"), ("lead time", r"(?i)lead time")):
        if not re.search(rx, doc):
            bad("MISSING " + name.upper(), f"the document must state {name} (from the facts sheet, or [CHECK: ...])")

    # Line items
    head, rows = find_table(doc, "unit price", "line total")
    lines = []
    if not head:
        bad("NO LINE ITEMS", "no line-item table with 'Unit price' and 'Line total' columns")
    else:
        ci, qi, ui, ti = col(head, "code"), col(head, "qty"), col(head, "unit price"), col(head, "line total")
        if None in (ci, qi, ui, ti):
            bad("LINE TABLE", "line-item table needs Code, Qty, Unit price and Line total columns")
        else:
            for r in rows:
                if len(r) <= max(ci, qi, ui, ti):
                    continue
                code = r[ci].strip("` ")
                tag = f"[{code}]"
                try:
                    qty = Decimal(r[qi].replace(",", ""))
                except Exception:
                    bad("BAD QTY", f"{tag} quantity '{r[qi]}' is not a number")
                    continue
                um, tm = MONEY_RE.search(r[ui]), MONEY_RE.search(r[ti])
                if not um or not tm:
                    if not CHECK_RE.search(" ".join(r)):
                        bad("NO PRICE", f"{tag} has no price and no [CHECK: ...]")
                    continue
                unit, total = money(um.group(0)), money(tm.group(0))
                if code in facts["prices"]:
                    if unit != facts["prices"][code]["price"]:
                        bad("PRICE NOT ON LIST", f"{tag} unit price {fmt(unit)} but the price list says {fmt(facts['prices'][code]['price'])}")
                elif scope and code in scope["oneoff"]:
                    if unit != scope["oneoff"][code]:
                        bad("PRICE NOT CONFIRMED", f"{tag} unit price {fmt(unit)} but the owner confirmed {fmt(scope['oneoff'][code])}")
                else:
                    bad("UNKNOWN CODE", f"{tag} is not on the price list or in the owner-confirmed prices")
                if r2(qty * unit) != total:
                    bad("LINE ARITHMETIC", f"{tag} {qty} x {fmt(unit)} = {fmt(r2(qty * unit))}, not {fmt(total)}")
                lines.append((code, qty, total))

    # Scope match
    if scope:
        doc_codes = {}
        for code, qty, _ in lines:
            doc_codes[code] = doc_codes.get(code, Decimal(0)) + qty
        for code, qty in scope["lines"]:
            if code not in doc_codes:
                bad("MISSING LINE", f"[{code}] is in the confirmed scope but not in the quote")
            elif doc_codes[code] != qty:
                bad("QTY NOT CONFIRMED", f"[{code}] quantity {doc_codes[code]} but the confirmed scope says {qty}")
        scope_codes = {c for c, _ in scope["lines"]}
        for code in doc_codes:
            if code not in scope_codes:
                bad("NOT IN SCOPE", f"[{code}] is quoted but not in the confirmed scope")
        for gap in scope["gaps"]:
            if not any(gap.lower() in c.lower() for c in CHECK_RE.findall(text)):
                bad("GAP NOT FLAGGED", f"'{gap}' is not confirmed in the scope but has no [CHECK: ...] in the document")

    # Totals and VAT
    allowed = set(facts["prices"][c]["price"] for c in facts["prices"]) | facts["money"]
    if scope:
        allowed |= set(scope["oneoff"].values()) | scope["money"]
    allowed |= {t for _, _, t in lines}
    subtotal = sum((t for _, _, t in lines), Decimal("0.00"))
    sub_v, _ = label_value(doc, r"Subtotal")
    vat_v, vat_line = label_value(doc, r"VAT")
    tot_v, _ = label_value(doc, r"Total")
    if lines:
        if sub_v is None:
            bad("NO SUBTOTAL", "the document needs a Subtotal line")
        elif sub_v != subtotal:
            bad("SUBTOTAL ARITHMETIC", f"lines add up to {fmt(subtotal)}, document says {fmt(sub_v)}")
        allowed.add(subtotal)
        if facts["vat_registered"]:
            if facts["vat_rate"] is None:
                bad("VAT RATE MISSING", "facts sheet says VAT registered but gives no VAT rate")
                want_vat = None
            else:
                want_vat = r2(subtotal * facts["vat_rate"] / 100)
            if vat_v is None:
                bad("NO VAT LINE", "the firm is VAT registered, so the document needs a VAT line")
            elif want_vat is not None and vat_v != want_vat:
                bad("VAT ARITHMETIC", f"VAT at {facts['vat_rate']}% of {fmt(subtotal)} is {fmt(want_vat)}, document says {fmt(vat_v)}")
            if facts["vat_number"] and facts["vat_number"].replace(" ", "") not in doc.replace(" ", ""):
                bad("NO VAT NUMBER", "a VAT-registered firm's quote should show its VAT number from the facts sheet")
            if re.search(r"(?i)not VAT registered|not registered for VAT", doc):
                bad("VAT STATEMENT", "the document says the firm is not VAT registered, but the facts sheet says it is")
            want_total = subtotal + (want_vat or Decimal(0))
            allowed.add(want_vat or Decimal(0))
        else:
            if vat_v is not None:
                bad("VAT NOT REGISTERED", f"the facts sheet says not VAT registered, but the document charges VAT: '{vat_line}'")
            for m in re.finditer(r"(?i)(?:plus|\+|inc\.?|incl\.?|including|excluding|ex\.?|exc\.?)\s+VAT\b", doc):
                bad("VAT NOT REGISTERED", f"'{m.group(0)}' - the firm is not VAT registered")
            if not re.search(r"(?i)not VAT registered|not registered for VAT", doc):
                bad("VAT STATEMENT", "a firm that is not VAT registered should say so plainly in the document (no VAT is charged)")
            want_total = subtotal
        if tot_v is None:
            bad("NO TOTAL", "the document needs a Total line")
        elif tot_v != want_total:
            bad("TOTAL ARITHMETIC", f"total should be {fmt(want_total)}, document says {fmt(tot_v)}")
        allowed.add(want_total)
        if facts["deposit_pct"] is not None:
            dep = r2(want_total * facts["deposit_pct"] / 100)
            allowed |= {dep, want_total - dep}
            dep_v, _ = label_value(doc, r"Deposit")
            if dep_v is not None and dep_v != dep:
                bad("DEPOSIT ARITHMETIC", f"{facts['deposit_pct']}% of {fmt(want_total)} is {fmt(dep)}, document says {fmt(dep_v)}")
            bal_v, _ = label_value(doc, r"Balance")
            if bal_v is not None and bal_v != want_total - dep:
                bad("BALANCE ARITHMETIC", f"balance should be {fmt(want_total - dep)}, document says {fmt(bal_v)}")
        if facts["minimum"] is not None and want_total < facts["minimum"] and not re.search(r"(?i)minimum", doc):
            bad("MINIMUM CHARGE", f"total {fmt(want_total)} is under the minimum order charge {fmt(facts['minimum'])} and the document does not deal with it")

    # Every figure in the document must trace
    doc_money = [money(m.group(0)) for m in MONEY_RE.finditer(doc)]
    for v in sorted(set(doc_money)):
        if v not in allowed:
            bad("UNTRACED FIGURE", f"{fmt(v)} is not on the price list, the confirmed scope or worked from them")
    if trace:
        trace_money = {money(m.group(0)) for m in MONEY_RE.finditer(trace)}
        for v in sorted(set(doc_money)):
            if v not in trace_money:
                bad("NOT IN TRACE TABLE", f"{fmt(v)} appears in the document but not in Part B")
    plain_doc = MONEY_RE.sub("", doc)
    for m in BARE_PRICE_RE.finditer(plain_doc):
        v = money(m.group(1))
        src = facts["text"] + (scope["text"] if scope else "")
        if v not in allowed and not re.search(r"(?<![\d.])" + re.escape(m.group(1)) + r"(?![\d])", src):
            bad("UNTRACED FIGURE", f"{m.group(1)} (no £ sign) is not on the price list or in the scope")
    pct_ok = facts["pcts"] | (scope["pcts"] if scope else set())
    for m in PCT_RE.finditer(doc):
        if Decimal(m.group(1)) not in pct_ok:
            bad("UNTRACED RATE", f"{m.group(0)} is not in the facts sheet or scope")
    dur_ok = facts["durations"] | (scope["durations"] if scope else set())
    for d in sorted(durations(doc)):
        if d not in dur_ok:
            bad("UNTRACED TERM", f"'{d}' (lead time, payment term or validity) is not in the facts sheet or scope")
    date_ok = {qdate} | (scope["dates"] if scope else set())
    if qdate and facts["validity_days"]:
        date_ok.add(qdate + timedelta(days=facts["validity_days"]))
    date_ok |= {parse_date(m.group(0)) for m in DATE_RE.finditer(facts["text"])}
    for m in DATE_RE.finditer(doc):
        if parse_date(m.group(0)) not in date_ok:
            bad("UNTRACED DATE", f"{m.group(0)} is not the quote date, the validity date or a date in the scope")

    # Placeholders and pressure words
    for m in PLACEHOLDER_RE.finditer(doc):
        bad("PLACEHOLDER", f"'{m.group(0)}' - only [CHECK: ...] is allowed for gaps")
    allow_text = facts["text"]
    never = section(allow_text, r"Lines we never want")
    if never:
        allow_text = allow_text.replace(never, "")
    allow_text = "\n".join(l for l in allow_text.splitlines()
                           if not re.search(r"(?i)\bnever\b|\bdo not\b|\bdon't\b|:\s*none\b", l))
    for rx, label in PRESSURE:
        if re.search(rx, doc) and not re.search(rx, allow_text):
            bad("NOT IN FACTS", f"{label} wording ('{re.search(rx, doc).group(0)}') that the facts sheet does not allow")
    if facts["business"] and facts["business"].lower() not in doc.lower():
        bad("NO BUSINESS NAME", f"the document must name the business ('{facts['business']}')")

    out = list(dict.fromkeys(out))
    return out, len(lines), len(CHECK_RE.findall(doc)), len(set(doc_money))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("quote")
    ap.add_argument("--facts", required=True)
    ap.add_argument("--scope")
    a = ap.parse_args()
    findings, n_lines, n_checks, n_money = check(a.quote, a.facts, a.scope)
    if findings:
        for f in findings:
            print(f)
        print(f"\nFAIL: {len(findings)} findings ({n_lines} line items read)")
        sys.exit(1)
    print(f"PASS: {n_lines} line items, {n_money} figures traced, {n_checks} [CHECK] gaps flagged. Nothing sent.")
    sys.exit(0)


if __name__ == "__main__":
    main()
