#!/usr/bin/env python3
"""Build tests/site-bad from tests/site-pass by adding the mistakes the guard must catch.

The fake keys are assembled here at run time from pieces, so this repository never
contains a string shaped like a real key. Every value is made up and works nowhere.
Run from the tests folder:  python3 make_bad_site.py
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC, DST = HERE / "site-pass", HERE / "site-bad"

# Fictional, non-working values, split so no scanner matches this source file.
FAKE_STRIPE = "sk" + "_live_" + "Tz9QmW4kLpR8vN2xB7cD5fGh"
FAKE_ANTHROPIC = "sk" + "-ant-" + "api03-" + "Qw7Er5Ty3Ui1Op9As8Df6Gh4Jk2Lz"
FAKE_SMTP = "Hx7q" + "Pw2m" + "Zr91vK"


def edit(rel, old, new):
    p = DST / rel
    text = p.read_text(encoding="utf-8")
    if old not in text:
        raise SystemExit("make_bad_site: '%s' not found in %s" % (old, rel))
    p.write_text(text.replace(old, new, 1), encoding="utf-8")


def write(rel, text):
    p = DST / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def main():
    if DST.exists():
        shutil.rmtree(DST)
    shutil.copytree(SRC, DST)

    # G1: a live payment key pasted into front-end code; a placeholder that must NOT be flagged.
    edit("js/site.js", "// Marks the current page in the menu.\n",
         "// Marks the current page in the menu.\n"
         "const PAYMENT_KEY = \"" + FAKE_STRIPE + "\";\n"
         "const mailer = { user: \"hello\", password: \"${SMTP_PASS}\" };\n")
    # G2 + G1: a real .env and a Claude Code local settings file with a key baked into an allow rule.
    write(".env", "FORM_ENDPOINT_ID=enquiry\nSMTP_PASS=\"" + FAKE_SMTP + "\"\n")
    write(".claude/settings.local.json",
          '{\n  "permissions": {\n    "allow": [\n      "Bash(ANTHROPIC_API_KEY=' + FAKE_ANTHROPIC + ' node scripts/alt-text.js)"\n    ]\n  }\n}\n')
    # G3: the ignore rule for Claude Code's local settings removed.
    edit(".gitignore", ".claude/settings.local.json\n", "")
    # G4 + G6: the contact form pointed at a dev server, sent by GET, message field unnamed, email as text.
    edit("contact/index.html", 'action="https://forms.brackenfold.example/f/enquiry" method="post"',
         'action="http://localhost:3000/api/contact" method="get"')
    edit("contact/index.html", '<input id="email" name="email" type="email"', '<input id="email" name="email" type="text"')
    edit("contact/index.html", '<textarea id="message" name="message"', '<textarea id="message"')
    # G5 + G6: a gallery link and team photo that do not exist; a staging noindex left on.
    edit("about.html", '<p><a href="contact/">Get in touch</a></p>',
         '<p><img src="img/team.jpg" alt="The team"> <a href="/gallery/">See our work</a> <a href="contact/">Get in touch</a></p>')
    edit("about.html", '<meta charset="utf-8">', '<meta charset="utf-8">\n  <meta name="robots" content="noindex, nofollow">')
    # G6 + G7: an unresolved merge and a console.log in the home page.
    edit("index.html", "    <h1>Fitted kitchens, stairs and doors, made in our own workshop</h1>\n",
         "<<<<<<< HEAD\n    <h1>Fitted kitchens, stairs and doors, made in our own workshop</h1>\n=======\n"
         "    <h1>Kitchens and stairs</h1>\n>>>>>>> new-hero\n")
    edit("index.html", '<script src="js/site.js"></script>', '<script src="js/site.js"></script>\n  <script>console.log("hero test");</script>')
    # G8: a 3 MB brochure dropped into the site.
    (DST / "assets").mkdir(exist_ok=True)
    (DST / "assets" / "brochure.pdf").write_bytes(b"%PDF-1.4\n" + b"0" * (3 * 1024 * 1024))
    # G9: a row signed by someone not on the allowed list.
    log = DST / ".ship" / "reviews.csv"
    rows = log.read_text(encoding="utf-8").splitlines()
    rows = [r.replace("Morven Ashby", "Site Bot") if r.startswith("thank-you.html,") else r for r in rows]
    log.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print("built %s" % DST)


if __name__ == "__main__":
    main()
