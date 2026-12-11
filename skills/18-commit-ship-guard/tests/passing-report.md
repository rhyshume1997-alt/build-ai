# Ship report - Brackenfold Joinery website - 11 December 2026

> Fictional test. Brackenfold Joinery, its people and every value are made up. The site is tests/site-bad/, built by tests/make_bad_site.py.
Status: CHECK ONLY - nothing committed, pushed or deployed.
Reviewer: Morven Ashby
Today: 11 December 2026
Settings: fictional-guard-settings.md
Change: new hero heading, team photo and gallery link on About, contact form moved to the new form handler
Files checked: 12 (all files; no changed list given)
Verdict: DO NOT SHIP
Blocks: 25 | Warnings: 3

## Part A: Checklist
| Check | Result | Findings |
| --- | --- | --- |
| G1 Secrets in files | FAIL | 3 |
| G2 Secret and local-only files | FAIL | 2 |
| G3 Ignore rules | FAIL | 1 |
| G4 Forms send somewhere real | FAIL | 5 |
| G5 Internal links and assets | FAIL | 2 |
| G6 Staging and merge leftovers | FAIL | 3 |
| G7 Debug leftovers | WARN | 2 |
| G8 Large files | WARN | 1 |
| G9 Every change reviewed | FAIL | 9 |

## Part B: Blocks to fix
Secrets first. A key that has been in a commit, a deploy or a public repo is treated as leaked: revoke and rotate it at the provider, then remove it. Editing the file alone does not stop a copied key working.

- G1 SECRET js/site.js:2 - a Stripe live key (starts sk_l, 32 characters) is in front-end code that every visitor downloads. Fix: revoke and rotate the key in the Stripe dashboard, delete the line, and keep payment calls on the server with the key in an environment variable.
- G1 SECRET .claude/settings.local.json:4 - an Anthropic API key (starts sk-a, 42 characters) saved inside a Claude Code allow rule. Fix: rotate the key at the provider, delete the rule, and reference the variable name instead of pasting the value into commands.
- G1 SECRET .env:2 - the SMTP password (starts Hx7q, 14 characters). Fix: rotate the mailbox password, keep .env local only.
- G2 SECRET-FILE .env - a local secrets file is in the change. Fix: remove it from the change (git rm --cached .env) and keep .env.example as the template.
- G2 SECRET-FILE .claude/settings.local.json - Claude Code's per-machine settings are in the change. Fix: git rm --cached .claude/settings.local.json.
- G3 GITIGNORE .gitignore - the .claude/settings.local.json line was removed. Fix: add it back so every clone and container ignores it.
- G4 FORM contact/index.html:15 - action points at http://localhost:3000/api/contact, so the live form posts to a dev server. Fix: use the agreed endpoint https://forms.brackenfold.example/f/enquiry.
- G4 FORM contact/index.html:15 - method is GET. Fix: method="post".
- G4 FORM contact/index.html:19 - the email field is type=text. Fix: type="email".
- G4 FORM contact/index.html:23 - the message box has no name, so the enquiry text is never sent. Fix: name="message".
- G4 FORM contact/index.html:15 - the required field 'message' is missing as a result. Fix: same as above.
- G5 LINK about.html:18 - img/team.jpg is not in the site. Fix: add the approved photo or remove the tag.
- G5 LINK about.html:18 - /gallery/ does not exist yet. Fix: remove the link until the gallery page is built.
- G6 LEFTOVER about.html:5 - a robots noindex tag from staging. Fix: remove it.
- G6 LEFTOVER contact/index.html:15 - http://localhost:3000 in the page. Fix: as the form action fix.
- G6 LEFTOVER index.html:16 - unresolved merge conflict markers around the heading. Fix: pick one heading with the owner and delete the markers.
- G9 REVIEW .claude/settings.local.json - not reviewed. Fix: remove from the change (see G2).
- G9 REVIEW .env - not reviewed. Fix: remove from the change (see G2).
- G9 REVIEW .gitignore - changed after review. Fix: Morven reviews the new version and adds its hash to the log.
- G9 REVIEW about.html - changed after review. Fix: as above, after the G5 and G6 fixes.
- G9 REVIEW assets/brochure.pdf - not reviewed. Fix: Morven decides whether the brochure goes on the site.
- G9 REVIEW contact/index.html - changed after review. Fix: review after the G4 fixes.
- G9 REVIEW index.html - changed after review. Fix: review after the merge is resolved.
- G9 REVIEW js/site.js - changed after review. Fix: review after the key is removed.
- G9 REVIEW thank-you.html - the review row is signed 'Site Bot', who is not an allowed reviewer. Fix: a person on the list reviews it. An agent never signs the review log.

## Part C: Warnings
- G7 DEBUG index.html:26 - console.log("hero test") in an inline script. Remove before launch.
- G7 DEBUG js/site.js:4 - a TODO about the gallery link. Fine to keep if the owner knows.
- G8 LARGE-FILE assets/brochure.pdf - 3.0 MB, over the 2 MB limit. Compress it or link to it elsewhere.

## Part D: Not checked and handoffs
- Not checked: whether the form handler actually delivers to the inbox. After the fix, send one marked test enquiry from the live page and confirm it arrives.
- Not checked: how the site looks on a phone, spelling, prices or claims on the pages, and external links. A person reads the pages.
- Not checked: git history. If the Stripe or Anthropic key was ever committed or pushed before today, it is in history even after removal; rotating it is the fix.
- Secret values are not repeated in this report; only the first four characters and the length.
- Handoffs: Morven to fix the blocks with the developer, review each changed file, then run the guard again. The deploy waits for a clean run.

Nothing committed, pushed or deployed. Morven Ashby decides when this change ships, after a clean guard run.
