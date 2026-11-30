---
name: 07-security-pr-review
description: Reviews a pull request or pending diff for security vulnerabilities and merge-readiness (correctness, tests, maintainability), reporting findings with file:line, severity, evidence and a suggested fix. Use when asked to review a PR, check a diff before merge, run a security review, or audit changes for injection, secrets, auth or access-control bugs. Read-only by default; never edits code, pushes, approves or merges without explicit human instruction.
---

# Security and PR Review

A two-pass reviewer for changes *before* they merge: a **security pass** (what could an attacker do with this change?) and a **PR pass** (is it correct, tested and maintainable?). Output is a single report a human can act on in minutes.

## When to use

- "Review this PR / branch / diff", "is this safe to merge?", "security review my changes".
- Before merging AI-written code, client website changes, or anything touching auth, payments, forms, file uploads, or secrets.
- As a second opinion in a **fresh session** separate from the one that wrote the code (reviewing your own context tends to miss things).

Do **not** use it as a penetration test of a live system, and never probe hosts or URLs you were not asked to test.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| The change | Yes | `git diff main...HEAD`, a PR number/URL, or a pasted diff |
| Base branch | No | Default `main` |
| Context | No | What the change is meant to do, threat model, stack |
| Scope flags | No | `security-only`, `pr-only`, or both (default both) |

If only a PR URL is given and no tool can read it, ask for the diff. Do not guess the contents.

## Steps

1. **Collect the change.** Run `git diff --unified=5 <base>...HEAD` (or read the PR). List changed files and line counts. If the diff is over ~1,500 changed lines, say so and review highest-risk files first (auth, input handling, DB, config, CI, dependencies).
2. **Optional mechanical pre-pass.** If Python is available, run `python scripts/scan_diff.py <diff-file>` from this skill folder. It flags obvious patterns (hard-coded secrets, string-built SQL, `eval`, shell with user input, disabled TLS checks, `innerHTML`, weak hashes, debug flags). Treat its hits as *leads*, not findings; confirm each one by reading code. If tools like Semgrep, gitleaks or `npm audit` / `pip-audit` exist in the repo, run them and cite their output.
3. **Security pass.** For each changed hunk, read enough surrounding code to know where data comes from. Check:
   - Injection: SQL/NoSQL, command, template, path traversal, LDAP, header.
   - XSS and unsafe rendering; CSRF on state-changing routes.
   - AuthN/AuthZ: missing checks, IDOR (object ID from user without ownership check), privilege changes.
   - Secrets: keys, tokens, passwords, connection strings in code, tests, config or logs.
   - Crypto: weak hashes for passwords (MD5/SHA1/unsalted), hand-rolled crypto, disabled certificate verification.
   - Deserialisation, SSRF (user-controlled URLs fetched server-side), open redirects, file upload type/size.
   - Dependencies added or bumped: known-vulnerable, typosquats, unpinned.
   - CI/CD and infra: workflows using `pull_request_target` with checkout of PR code, broad tokens, public buckets.
   - Data protection: personal data logged or exposed (GDPR relevance).
4. **Rate each finding.** Severity: Critical / High / Medium / Low. Confidence: Confirmed (traced source to sink) / Likely / Needs check. Drop anything you cannot tie to a specific line. Prefer fewer, true findings over a long noisy list.
5. **PR pass.** Check: does the change do what the description says; obvious logic bugs and edge cases (null, empty, off-by-one, timezones); error handling; tests added or updated for the new behaviour; naming/dead code/duplication; breaking changes to APIs or schemas; migration safety.
6. **Write the report** in the format below. Suggested fixes are shown as small code snippets or diffs **in the report**, not applied.
7. **Stop.** Ask whether the human wants any fix applied. Only then edit, and only the files agreed.

## Output format

```markdown
# Review: <branch or PR> (<N> files, +A/-D)
Verdict: Block / Fix before merge / OK with nits / OK
Scope: security + PR | Base: main | Pre-pass: scan_diff.py (X leads, Y confirmed)

## Security findings
| # | Severity | Confidence | Location | Issue | Fix |
|---|---|---|---|---|---|
| S1 | High | Confirmed | app/db.py:42 | SQL built from `request.args["q"]` | Use parameterised query |

Details per finding: source -> sink trace, why it is exploitable, fix snippet.

## PR findings
- P1 (bug) file:line — ...
- P2 (tests) — ...

## Not checked / limits
- e.g. runtime config, infra outside the diff, dependency CVE database not available
```

## Guardrails

- **Read-only by default.** No edits, commits, pushes, approvals, merges, or PR comments unless the human asks for that exact action.
- **No live attacks.** Do not send exploit payloads to real hosts. Explain exploitability from code.
- **No invented findings or CVEs.** Every finding cites a file and line in the diff or its surrounding code. Cite CVE IDs only if a tool output or advisory shows them.
- **Secrets:** if you find a real-looking secret, show only the first 4 characters, recommend rotation, and do not copy it elsewhere.
- **Say what you did not check.** A clean report is "no issues found in what was reviewed", never "this is secure".
- Not a substitute for a professional pentest or compliance audit; say so for regulated or high-risk systems.

## Tool notes

- **Claude Code:** place in `.claude/skills/07-security-pr-review/`. Works alongside the built-in `/security-review` and the `anthropics/claude-code-security-review` GitHub Action; use this skill when you want the combined security + PR report, the pre-pass script, and the read-only rule. Run in a fresh session from the one that wrote the code.
- **GitHub Copilot:** put it in `.github/skills/07-security-pr-review/` (or wherever your Agent Skills host loads skills); ask Copilot Chat "review this PR using the security-pr-review skill" with the diff attached.
- **Grok Build:** drop the folder into `~/.grok/skills/`; give it the diff path.
- The script needs only Python 3 standard library.
