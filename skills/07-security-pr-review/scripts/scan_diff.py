#!/usr/bin/env python3
"""Mechanical pre-pass for added lines in a unified diff. Leads only, not findings.
Usage: python scan_diff.py <file.diff>   (or pipe a diff on stdin)"""
import re, sys

RULES = [
    ("secret", "High", r"(?i)(api[_-]?key|secret|token|passw(or)?d)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
    ("secret", "High", r"(AKIA[0-9A-Z]{16}|sk_live_[0-9A-Za-z]{10,}|ghp_[0-9A-Za-z]{20,})"),
    ("sql-injection", "High", r"(?i)(execute|query|raw)\s*\(\s*(f['\"]|['\"][^'\"]*['\"]\s*(\+|%)|.*\.format\()"),
    ("command-injection", "High", r"(os\.system\(|subprocess\.\w+\(.*shell\s*=\s*True|child_process\.exec\()"),
    ("code-eval", "High", r"(?<![\w.])(eval|exec)\s*\("),
    ("xss", "Medium", r"(\.innerHTML\s*=|dangerouslySetInnerHTML|\|\s*safe\b|mark_safe\()"),
    ("tls-disabled", "Medium", r"(verify\s*=\s*False|rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED)"),
    ("weak-hash", "Medium", r"(?i)(hashlib\.(md5|sha1)\(|createHash\(['\"](md5|sha1))"),
    ("debug-on", "Low", r"(?i)(debug\s*=\s*True|app\.run\(.*debug\s*=\s*True)"),
    ("unsafe-deserialise", "High", r"(pickle\.loads?\(|yaml\.load\((?!.*SafeLoader))"),
    ("ci-risk", "Medium", r"pull_request_target"),
]

def scan(text):
    hits, path, line_no = [], "?", 0
    for raw in text.splitlines():
        if raw.startswith("+++ "):
            path = raw[4:].removeprefix("b/"); continue
        m = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)", raw)
        if m:
            line_no = int(m.group(1)) - 1; continue
        if raw.startswith("+") and not raw.startswith("+++"):
            line_no += 1
            for kind, sev, pat in RULES:
                if re.search(pat, raw[1:]):
                    hits.append((sev, kind, f"{path}:{line_no}", raw[1:].strip()[:100]))
        elif not raw.startswith("-"):
            line_no += 1
    return hits

if __name__ == "__main__":
    data = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()
    hits = scan(data)
    for sev, kind, loc, code in hits:
        if kind == "secret":
            code = re.sub(r"(['\"])([^'\"]{4})[^'\"]*(['\"])", r"\1\2****\3", code)
        print(f"{sev:6} {kind:18} {loc:28} {code}")
    print(f"-- {len(hits)} lead(s). Confirm each by reading the code; these are not findings.")
