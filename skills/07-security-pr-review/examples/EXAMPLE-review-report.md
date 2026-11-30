> **EXAMPLE OUTPUT.** Produced by running this skill on `tests/vulnerable-sample.diff`, a fictional, deliberately vulnerable Flask change. Not a real project or client.

# Review: feature/search-and-invoices (1 file, +20/-0)
Verdict: **Block**
Scope: security + PR | Base: main | Pre-pass: scan_diff.py (5 leads, 5 confirmed) + 2 found by manual review

## Security findings
| # | Severity | Confidence | Location | Issue | Fix |
|---|---|---|---|---|---|
| S1 | Critical | Confirmed | app/routes.py:21 | Command injection: `request.args["host"]` concatenated into `os.system` | `subprocess.run(["ping","-c","1",host])` after validating host against a hostname/IP pattern |
| S2 | High | Confirmed | app/routes.py:11 | SQL injection: `q` interpolated into an f-string query | Parameterised `LIKE ?` with `(f"%{q}%",)` |
| S3 | High | Confirmed | app/routes.py:12 | Server-side template injection / XSS: user `q` concatenated into `render_template_string` | Use a template file and pass `q` as a variable (auto-escaped) |
| S4 | High | Confirmed | app/routes.py:4 | Live-format payment secret in source (`sk_l****`) | Remove, rotate the key, load from env/secret store |
| S5 | High | Likely | app/routes.py:14-17 | IDOR: any visitor can read any invoice by ID; no login or ownership check | `@login_required` and filter `WHERE id=? AND customer_id=?` |
| S6 | Medium | Confirmed | app/routes.py:25 | Passwords hashed with unsalted MD5 | `argon2-cffi` or `werkzeug.security.generate_password_hash` |
| S7 | Low | Confirmed | app/routes.py:28 | `debug=True` exposes the Werkzeug debugger (remote code execution if reachable) | Drive debug from env; never in production |

**S1 trace:** source `request.args["host"]` (line 21) -> sink `os.system` (line 21). Input `host=x;cat /etc/passwd` would run a second command. Not tested against any live host.

## PR findings
- P1 (bug) app/routes.py:21 — `request.args["host"]` raises KeyError (500) when missing; use `.get` and return 400.
- P2 (bug) app/routes.py:10,16 — new DB connection per request, never closed; use app-context connection helper.
- P3 (tests) — no tests added for `/search`, `/invoice`, `/ping`. Add at least: search with quote character, invoice owned by another user returns 403/404, ping rejects `;`.
- P4 (design) — `/ping` exposes a network tool to the public; confirm it is needed at all.

## Not checked / limits
- Runtime config, auth setup outside this diff, deployment, dependency CVEs (no lockfile in diff).
- S5 marked Likely: there may be auth middleware elsewhere; confirm.
