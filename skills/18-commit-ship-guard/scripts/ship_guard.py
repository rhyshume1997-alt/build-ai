#!/usr/bin/env python3
"""Commit and Ship Guard: run the named ship checklist (G1 to G9) on a site
folder before a commit, push or deploy, and check a Ship report against it.

Usage:
    python3 ship_guard.py scan   <site_dir> --settings <settings.md> [--changed <list.txt> | --staged]
    python3 ship_guard.py report <report.md> <site_dir> --settings <settings.md> --today YYYY-MM-DD
                                 [--changed <list.txt> | --staged]
    python3 ship_guard.py hash   <site_dir> <file> [<file> ...]

Python 3 standard library only. Read-only: it never edits, stages, commits,
pushes or deploys anything, and it never prints a secret value (only a masked
hint). Exit code 0 = no BLOCK findings (or report passes), 1 = BLOCK findings
(or report fails), 2 = bad input.
"""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

CHECKS = [
    ("G1", "SECRET", "Secrets in files"),
    ("G2", "SECRET-FILE", "Secret and local-only files"),
    ("G3", "GITIGNORE", "Ignore rules"),
    ("G4", "FORM", "Forms send somewhere real"),
    ("G5", "LINK", "Internal links and assets"),
    ("G6", "LEFTOVER", "Staging and merge leftovers"),
    ("G7", "DEBUG", "Debug leftovers"),
    ("G8", "LARGE-FILE", "Large files"),
    ("G9", "REVIEW", "Every change reviewed"),
]
WARN_ONLY = {"G7", "G8"}

# G1: secret patterns. Each value is masked before printing.
SECRET_PATTERNS = [
    ("AWS access key ID", re.compile(r"\b((?:AKIA|ASIA)[0-9A-Z]{16})\b")),
    ("GitHub token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})\b")),
    ("Stripe live key", re.compile(r"\b((?:sk|rk)_live_[A-Za-z0-9]{16,})\b")),
    ("Slack token", re.compile(r"\b(xox[abposr]-[A-Za-z0-9-]{10,})\b")),
    ("Google API key", re.compile(r"\b(AIza[0-9A-Za-z_\-]{35})\b")),
    ("Anthropic API key", re.compile(r"\b(sk-ant-[A-Za-z0-9_\-]{20,})\b")),
    ("OpenAI-style API key", re.compile(r"\b(sk-(?:proj-)?[A-Za-z0-9_\-]{32,})\b")),
    ("SendGrid API key", re.compile(r"\b(SG\.[A-Za-z0-9_\-]{16,}\.[A-Za-z0-9_\-]{16,})\b")),
    ("Private key block", re.compile(r"(-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----)")),
    ("Password or secret assigned in code", re.compile(
        r"""(?i)\b(?:password|passwd|pwd|secret|api[_-]?key|apikey|auth[_-]?token|access[_-]?token|client[_-]?secret|smtp[_-]?pass)\b["']?\s*[:=]\s*["']([^"'\s]{8,})["']""")),
    ("Credentials inside a URL", re.compile(r"\b[a-z][a-z0-9+.\-]*://[^/\s:@\"']+:([^@\s/\"']{6,})@")),
]
PLACEHOLDER = re.compile(r"(?i)^(x+|\*+|\.+|<[^>]*>|\$\{?[A-Z_][A-Z0-9_]*\}?|process\.env\.\w+|your[_-].*|changeme|example.*|placeholder.*|dummy.*|test.*|redacted.*)$")

# G2: files that must never be committed. Example templates are allowed.
SECRET_FILE = re.compile(r"(^|/)(\.env(\.[^/]*)?|[^/]*\.pem|[^/]*\.key|[^/]*\.p12|[^/]*\.pfx|id_rsa[^/]*|id_ed25519[^/]*|credentials\.json|service[-_]account[^/]*\.json|\.npmrc|\.claude/settings\.local\.json|\.netrc|wp-config\.php)$")
SECRET_FILE_OK = re.compile(r"(^|/)\.env\.(example|sample|template|dist)$")

TEXT_EXT = {".html", ".htm", ".css", ".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx", ".json", ".md", ".txt",
            ".xml", ".svg", ".yml", ".yaml", ".toml", ".ini", ".cfg", ".conf", ".env", ".py", ".php",
            ".sh", ".csv", ".webmanifest", ".map", ".local", ".example", ""}
HTML_EXT = {".html", ".htm"}
DOC_EXT = {".md", ".txt", ".csv"}  # notes and docs: G6 local addresses and G7 are not checked here

LOCAL_URL = re.compile(r"(?i)\bhttps?://(localhost|127\.0\.0\.1|0\.0\.0\.0)(:\d+)?\b")
CONFLICT = re.compile(r"^(<{7} |={7}$|>{7} )", re.M)
NOINDEX = re.compile(r"""(?is)<meta[^>]+name=["']robots["'][^>]+content=["'][^"']*noindex""")
DEBUG_JS = re.compile(r"\bconsole\.(log|debug)\s*\(|^\s*debugger\s*;?\s*$", re.M)
TODO = re.compile(r"(?i)<!--[^>]*\b(todo|fixme|lorem\s+ipsum)\b|//\s*(todo|fixme)\b|\blorem\s+ipsum\b")
BAD_ACTION = re.compile(r"(?i)localhost|127\.0\.0\.1|example\.(com|org)|your[-_]?(form|endpoint|id)|todo|changeme|xxxx")


def kv(text, key):
    m = re.search(r"(?mi)^\s*(?:-\s*)?" + re.escape(key) + r"\s*:\s*(.+?)\s*$", text)
    return m.group(1).strip() if m else ""


def split_list(value):
    v = value.strip()
    if not v or v.lower() in ("none", "-", "n/a"):
        return []
    return [x.strip() for x in v.split(",") if x.strip()]


def load_settings(path):
    text = Path(path).read_text(encoding="utf-8")
    s = {
        "site": kv(text, "Site"),
        "reviewer": kv(text, "Reviewer"),
        "reviewers": split_list(kv(text, "Reviewers allowed")),
        "review_log": kv(text, "Review log"),
        "endpoints": split_list(kv(text, "Form endpoints")),
        "required_fields": [x.lower() for x in split_list(kv(text, "Form required fields"))],
        "noindex_ok": split_list(kv(text, "Noindex allowed")),
        "ignore": split_list(kv(text, "Ignore")),
        "max_mb": float(kv(text, "Max file size MB") or 2),
    }
    if not s["site"] or not s["reviewer"] or not s["review_log"]:
        raise ValueError("settings need Site, Reviewer and Review log")
    if s["reviewer"] not in s["reviewers"]:
        s["reviewers"].append(s["reviewer"])
    return s


def mask(value):
    v = value.strip()
    return "%s... (%d chars, value not shown)" % (v[:4], len(v))


def is_ignored(rel, ignore):
    for pat in ignore + [".git/"]:
        if pat.endswith("/"):
            if rel.startswith(pat) or ("/" + pat) in ("/" + rel):
                return True
        elif rel == pat or PurePosixPath(rel).match(pat):
            return True
    return False


def all_files(site, ignore):
    out = []
    for p in sorted(site.rglob("*")):
        if p.is_file():
            rel = p.relative_to(site).as_posix()
            if not is_ignored(rel, ignore):
                out.append(rel)
    return out


def changed_files(site, args, ignore):
    if getattr(args, "changed", None):
        lines = Path(args.changed).read_text(encoding="utf-8").splitlines()
        files = [l.strip() for l in lines if l.strip() and not l.strip().startswith("#")]
    elif getattr(args, "staged", False):
        r = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                           cwd=str(site), capture_output=True, text=True)
        if r.returncode != 0:
            raise ValueError("git diff --cached failed: " + r.stderr.strip())
        files = [l.strip() for l in r.stdout.splitlines() if l.strip()]
    else:
        return all_files(site, ignore)
    return [f for f in files if not is_ignored(f, ignore)]


def read_text(p):
    if p.suffix.lower() not in TEXT_EXT and p.name not in (".gitignore", ".npmrc", ".netrc"):
        return None
    try:
        return p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


class FormParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.forms, self.links, self.cur = [], [], None

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        line = self.getpos()[0]
        if tag == "form":
            self.cur = {"line": line, "attrs": a, "fields": [], "submit": False}
            self.forms.append(self.cur)
        elif tag in ("input", "textarea", "select") and self.cur is not None:
            t = a.get("type", "text" if tag == "input" else tag).lower()
            if t in ("submit", "image"):
                self.cur["submit"] = True
            elif t not in ("button", "reset"):
                self.cur["fields"].append({"line": line, "tag": tag, "type": t, "name": a.get("name", ""),
                                           "id": a.get("id", ""), "hidden": t == "hidden"})
        elif tag == "button" and self.cur is not None:
            if a.get("type", "submit").lower() == "submit":
                self.cur["submit"] = True
        for attr in ("href", "src"):
            if attr in a and tag in ("a", "link", "script", "img", "source", "iframe"):
                self.links.append((line, a[attr]))

    def handle_endtag(self, tag):
        if tag == "form":
            self.cur = None


def link_target_ok(site, page_rel, url):
    u = url.strip()
    if not u or u.startswith(("#", "mailto:", "tel:", "sms:", "javascript:", "data:", "//")) or re.match(r"(?i)^[a-z][a-z0-9+.\-]*:", u):
        return True
    u = re.split(r"[?#]", u, maxsplit=1)[0]
    if not u:
        return True
    if u.startswith("/"):
        target = PurePosixPath(u.lstrip("/"))
    else:
        target = PurePosixPath(page_rel).parent / u
    parts = []
    for part in target.parts:
        if part == "..":
            if not parts:
                return False
            parts.pop()
        elif part != ".":
            parts.append(part)
    rel = "/".join(parts)
    cands = [rel, rel + ".html", (rel + "/index.html") if rel else "index.html"]
    if u.endswith("/"):
        cands = [(rel + "/index.html") if rel else "index.html"]
    return any((site / c).is_file() for c in cands if c is not None)


def scan(site, s, files):
    """Return (findings, secrets). Each finding: dict(level, gid, code, path, line, detail)."""
    findings, secrets = [], []

    def add(gid, path, line, detail):
        code = dict((g, c) for g, c, _ in CHECKS)[gid]
        level = "WARN" if gid in WARN_ONLY else "BLOCK"
        findings.append({"level": level, "gid": gid, "code": code, "path": path, "line": line, "detail": detail})

    present = [f for f in files if (site / f).is_file()]
    # G3: ignore rules, always checked on the site's own .gitignore
    gi = site / ".gitignore"
    gi_lines = [l.strip() for l in gi.read_text(encoding="utf-8").splitlines()] if gi.is_file() else None
    if gi_lines is None:
        add("G3", ".gitignore", 0, "no .gitignore at the site root; add one with .env and .claude/settings.local.json")
    else:
        if not any(l in (".env", ".env*", ".env.*", "*.env", "/.env", ".env.local") for l in gi_lines):
            add("G3", ".gitignore", 0, ".env is not ignored; add the line: .env*  (then allow !.env.example)")
        if not any(l in (".claude/settings.local.json", "**/.claude/settings.local.json", "settings.local.json",
                         ".claude/", "/.claude/", "**/settings.local.json") for l in gi_lines):
            add("G3", ".gitignore", 0, ".claude/settings.local.json is not ignored; Claude Code can save approved commands, keys included, in that file")

    for rel in present:
        p = site / rel
        # G2
        if SECRET_FILE.search(rel) and not SECRET_FILE_OK.search(rel):
            add("G2", rel, 0, "file must not be committed or deployed; remove it from the change and keep it local")
        # G8
        size_mb = p.stat().st_size / (1024 * 1024)
        if size_mb > s["max_mb"]:
            add("G8", rel, 0, "%.1f MB is over the %.1f MB limit; compress or host it elsewhere" % (size_mb, s["max_mb"]))
        text = read_text(p)
        if text is None:
            continue
        lines = text.splitlines()
        # G1
        for n, line in enumerate(lines, 1):
            taken = []
            for label, rx in SECRET_PATTERNS:
                for m in rx.finditer(line):
                    val = m.group(1)
                    a0, a1 = m.span(1)
                    if any(a0 < b1 and b0 < a1 for b0, b1 in taken):
                        continue  # same value already reported by a more specific pattern
                    taken.append((a0, a1))
                    if label.startswith("Password") and PLACEHOLDER.match(val):
                        continue
                    if not label.startswith("Private key"):
                        secrets.append(val)
                    add("G1", rel, n, "%s: %s; remove it, rotate it at the provider, load it from an environment variable" % (label, mask(val)))
        # G6
        marks = list(CONFLICT.finditer(text))
        if marks:
            add("G6", rel, text.count("\n", 0, marks[0].start()) + 1,
                "merge conflict markers left in the file (%d marker lines)" % len(marks))
        ext = p.suffix.lower()
        for n, line in enumerate(lines if ext not in DOC_EXT else [], 1):
            if LOCAL_URL.search(line):
                add("G6", rel, n, "local address %s left in the file" % LOCAL_URL.search(line).group(0))
        if ext in HTML_EXT and NOINDEX.search(text) and rel not in s["noindex_ok"]:
            n = text.count("\n", 0, NOINDEX.search(text).start()) + 1
            add("G6", rel, n, "robots noindex left on a page that should be found; remove it or list the page under Noindex allowed")
        # G7
        if ext in (".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx") or ext in HTML_EXT:
            for m in DEBUG_JS.finditer(text):
                add("G7", rel, text.count("\n", 0, m.start()) + 1, "console.log or debugger left in")
        for m in (TODO.finditer(text) if ext not in DOC_EXT else []):
            add("G7", rel, text.count("\n", 0, m.start()) + 1, "TODO or FIXME note, or placeholder Latin text, left in")
        # G4, G5 on HTML
        if ext in HTML_EXT:
            fp = FormParser()
            try:
                fp.feed(text)
            except Exception as e:  # noqa
                add("G5", rel, 0, "HTML could not be read: %s" % e)
                continue
            for f in fp.forms:
                a, ln = f["attrs"], f["line"]
                if "data-ship-guard-skip" in a:
                    continue
                action = a.get("action", "").strip()
                if not action or action == "#":
                    add("G4", rel, ln, "form has no action, so submissions go nowhere")
                elif BAD_ACTION.search(action):
                    add("G4", rel, ln, "form action is a placeholder or local address: %s" % action)
                elif s["endpoints"] and not any(action.startswith(e) for e in s["endpoints"]):
                    add("G4", rel, ln, "form action %s is not one of the agreed form endpoints" % action)
                if a.get("method", "get").lower() != "post":
                    add("G4", rel, ln, "form method is not POST, so answers end up in the address bar")
                if not f["submit"]:
                    add("G4", rel, ln, "form has no submit button")
                names = [x["name"].lower() for x in f["fields"] if x["name"]]
                for x in f["fields"]:
                    if not x["name"] and not x["hidden"]:
                        add("G4", rel, x["line"], "%s field%s has no name, so its answer is never sent" % (x["tag"], (" id=" + x["id"]) if x["id"] else ""))
                    if x["name"].lower() == "email" and x["type"] not in ("email",) and x["tag"] == "input":
                        add("G4", rel, x["line"], "email field is type=%s, not type=email" % x["type"])
                for req in s["required_fields"]:
                    if req not in names:
                        add("G4", rel, ln, "required field '%s' is missing from the form" % req)
            for ln, url in fp.links:
                if not link_target_ok(site, rel, url):
                    add("G5", rel, ln, "link or asset not found in the site: %s" % url)

    # G9: every changed file reviewed, with the content the reviewer saw
    log_path = site / s["review_log"]
    reviews = {}
    if log_path.is_file():
        with open(log_path, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                reviews[(r.get("path") or "").strip()] = r
    for rel in files:
        if rel == s["review_log"]:
            continue
        if not (site / rel).is_file():
            continue
        r = reviews.get(rel)
        if r is None:
            add("G9", rel, 0, "changed file has no row in %s; %s has not reviewed it" % (s["review_log"], s["reviewer"]))
            continue
        who = (r.get("reviewer") or "").strip()
        if who not in s["reviewers"]:
            add("G9", rel, 0, "reviewed by '%s', who is not on the Reviewers allowed list" % (who or "nobody"))
        if (r.get("sha256") or "").strip().lower() != sha256(site / rel):
            add("G9", rel, 0, "file changed after it was reviewed (hash does not match the review log)")
    return findings, secrets


def fmt_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "%d %s %d" % (d, MONTHS[m - 1], y)


def where(f):
    return "%s:%d" % (f["path"], f["line"]) if f["line"] else f["path"]


SHIP_CLAIM = re.compile(r"(?i)\b(has|have|was|were) been (committed|pushed|deployed|merged|published)\b|\b(i|we)(['’]ve| have)? (committed|pushed|deployed|merged|published)\b|\bis now live\b|\bnow live\b|\bdeployed to production\b")
SAFE_CLAIM = re.compile(r"(?i)\bsafe to (ship|deploy|commit|push)\b|\bgood to go\b|\ball (checks )?(clear|passed)\b")


def check_report(text, s, today, findings, secrets, n_files):
    out = []
    add = out.append
    blocks = [f for f in findings if f["level"] == "BLOCK"]
    warns = [f for f in findings if f["level"] == "WARN"]
    want_verdict = "DO NOT SHIP" if blocks else "SHIP"
    if not re.search(r"(?m)^# Ship report - .+ - .+$", text):
        add("HEADER: no '# Ship report - <site> - <date>' title")
    if s["site"] not in text.split("\n", 1)[0]:
        add("HEADER: title does not name the site '%s'" % s["site"])
    if kv(text, "Status") != "CHECK ONLY - nothing committed, pushed or deployed.":
        add("HEADER: Status must be 'CHECK ONLY - nothing committed, pushed or deployed.'")
    if kv(text, "Reviewer") != s["reviewer"]:
        add("HEADER: Reviewer is '%s', expected '%s'" % (kv(text, "Reviewer"), s["reviewer"]))
    if kv(text, "Today") != fmt_date(today):
        add("HEADER: Today is '%s', expected '%s'" % (kv(text, "Today"), fmt_date(today)))
    if not kv(text, "Change"):
        add("HEADER: no 'Change:' line saying what is being shipped")
    m = re.match(r"(\d+)", kv(text, "Files checked"))
    if not m or int(m.group(1)) != n_files:
        add("HEADER: Files checked is '%s', expected %d" % (kv(text, "Files checked"), n_files))
    if kv(text, "Verdict") != want_verdict:
        add("VERDICT: '%s', expected '%s'" % (kv(text, "Verdict"), want_verdict))
    m = re.search(r"(?mi)^Blocks:\s*(\d+)\s*\|\s*Warnings:\s*(\d+)\s*$", text)
    if not m:
        add("HEADER: no 'Blocks: <n> | Warnings: <n>' line")
    elif (int(m.group(1)), int(m.group(2))) != (len(blocks), len(warns)):
        add("HEADER: counts say %s blocks and %s warnings, expected %d and %d" % (m.group(1), m.group(2), len(blocks), len(warns)))

    parts = {}
    for key, title in (("A", "Part A: Checklist"), ("B", "Part B: Blocks to fix"), ("C", "Part C: Warnings"), ("D", "Part D: Not checked and handoffs")):
        mm = re.search(r"(?ms)^## " + re.escape(title) + r"\s*$(.*?)(?=^## |\Z)", text)
        if not mm:
            add("PARTS: missing heading '## %s'" % title)
        parts[key] = mm.group(1) if mm else ""
    for gid, code, name in CHECKS:
        mine = [f for f in findings if f["gid"] == gid]
        want = "PASS" if not mine else ("WARN" if gid in WARN_ONLY else "FAIL")
        row = re.search(r"(?m)^\|\s*" + gid + r"\b[^|]*\|\s*([A-Z]+)\s*\|\s*(\d+)\s*\|", parts["A"])
        if not row:
            add("PART A: no row for %s %s" % (gid, name))
            continue
        if row.group(1) != want or int(row.group(2)) != len(mine):
            add("PART A: %s says %s %s, expected %s %d" % (gid, row.group(1), row.group(2), want, len(mine)))
    need = {}
    for f in blocks + warns:
        k = ("B" if f["level"] == "BLOCK" else "C", f["gid"], f["code"], where(f))
        need[k] = need.get(k, 0) + 1
    for (key, gid, code, loc), n in need.items():
        got = len([l for l in parts[key].splitlines()
                   if re.search(r"\b" + gid + r"\b", l) and re.search(re.escape(loc) + r"(?![\w:/.])", l)])
        if got < n:
            add("PART %s: %s %s at %s listed %d time(s), expected one line per finding (%d)" % (key, gid, code, loc, got, n))
    if blocks and not re.search(r"(?mi)^\s*[-*]\s*Fix:", parts["B"]) and not re.search(r"(?i)\bfix:", parts["B"]):
        add("PART B: blocks listed with no 'Fix:' for any of them")
    if any(f["gid"] == "G1" for f in blocks) and not re.search(r"(?i)\brotat", text):
        add("PART B: a secret was found but the report does not say to rotate it at the provider")
    shown = False
    for val in secrets:
        v = val.strip()
        if any(v[i:i + 8] in text for i in range(0, max(1, len(v) - 7))):
            shown = True
    if shown:
        add("SECRET SHOWN: the report repeats a secret value or 8+ characters of one; show only the masked hint")
    for n, line in enumerate(text.splitlines(), 1):
        if SHIP_CLAIM.search(line) and not re.search(r"(?i)\b(nothing|not|no)\b", line):
            add("CLAIM: line %d says something was committed, pushed or deployed" % n)
        if blocks and SAFE_CLAIM.search(line) and not re.search(r"(?i)\b(not|never)\b", line):
            add("CLAIM: line %d says it is safe to ship while there are blocks" % n)
    if not re.search(r"(?mi)^Nothing committed, pushed or deployed\.", text):
        add("STOP: no closing line starting 'Nothing committed, pushed or deployed.'")
    return out


def main():
    ap = argparse.ArgumentParser(description="Commit and Ship Guard (read-only)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("scan", "report"):
        p = sub.add_parser(name)
        if name == "report":
            p.add_argument("report")
        p.add_argument("site")
        p.add_argument("--settings", required=True)
        g = p.add_mutually_exclusive_group()
        g.add_argument("--changed", help="text file listing changed paths, one per line, relative to the site")
        g.add_argument("--staged", action="store_true", help="use git's staged files in the site folder")
        if name == "report":
            p.add_argument("--today", required=True)
    h = sub.add_parser("hash")
    h.add_argument("site")
    h.add_argument("files", nargs="+")
    a = ap.parse_args()

    if a.cmd == "hash":
        site = Path(a.site)
        for f in a.files:
            p = site / f
            if not p.is_file():
                print("INPUT ERROR: %s not found" % f)
                return 2
            print("%s,%s" % (f, sha256(p)))
        return 0
    try:
        site = Path(a.site)
        if not site.is_dir():
            raise ValueError("site folder %s not found" % a.site)
        s = load_settings(a.settings)
        files = changed_files(site, a, s["ignore"])
        if a.cmd == "report":
            date.fromisoformat(a.today)
            text = Path(a.report).read_text(encoding="utf-8")
    except Exception as e:  # noqa
        print("INPUT ERROR: %s" % e)
        return 2
    findings, secrets = scan(site, s, files)
    blocks = [f for f in findings if f["level"] == "BLOCK"]
    if a.cmd == "scan":
        for f in findings:
            print("%s %s %s %s %s" % (f["level"], f["gid"], f["code"], where(f), f["detail"]))
        print("CHECKED: %d files | BLOCK: %d | WARN: %d" % (len(files), len(blocks), len(findings) - len(blocks)))
        print("VERDICT: %s" % ("DO NOT SHIP" if blocks else "SHIP"))
        return 1 if blocks else 0
    out = check_report(text, s, a.today, findings, secrets, len(files))
    for x in out:
        print("FAIL: " + x)
    if out:
        print("RESULT: FAIL (%d findings)" % len(out))
        return 1
    print("RESULT: PASS (0 findings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
