#!/usr/bin/env python3
"""Check a GTM pack draft for the skill's hard rules. Does not send anything.
Usage: python check_draft.py <pack.md>"""
import re, sys
from pathlib import Path

REQUIRED = [
    (r"(?i)DRAFT", "must be labelled DRAFT / not sent"),
    (r"(?i)(reply ['\"]?unsubscribe|unsubscribe['\"]? and I|working opt-out)", "must include an actionable unsubscribe / opt-out"),
    (r"(?i)(united kingdom|UK|[A-Z]{1,2}\d[\dA-Z]?\s*\d[A-Z]{2}|\d{5}(-\d{4})?)", "must include a physical postal address cue"),
    (r"(?i)SOURCE NEEDED|source page|https?://|fixture", "claims must point at a source"),
]

FORBIDDEN = [
    (r"(?i)I (saw|noticed) you were struggling", "invented struggle language"),
    (r"(?i)\b(Re:|Fwd:)\s", "deceptive Re:/Fwd: subject"),
    (r"(?i)we (helped|saved|grew) .{0,40}(\d+%|£\d|\$\d)", "possible invented results — check source"),
]

def main(path):
    text = Path(path).read_text()
    fails = []
    for pat, msg in REQUIRED:
        if not re.search(pat, text):
            fails.append("MISSING: " + msg)
    for pat, msg in FORBIDDEN:
        if re.search(pat, text):
            fails.append("FORBIDDEN: " + msg)
    if "not sent" not in text.lower() and "do not send" not in text.lower():
        fails.append("MISSING: explicit 'not sent' / 'do not send'")
    if re.search(r"(?i)Suppression checked:\s*no", text) and re.search(r"(?i)send-ready", text):
        fails.append("FORBIDDEN: marked send-ready while suppression unchecked")
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print("PASS: required labels present, no forbidden patterns matched.")
    print("This does not prove the facts are true — a human still has to approve.")

if __name__ == "__main__":
    main(sys.argv[1])
