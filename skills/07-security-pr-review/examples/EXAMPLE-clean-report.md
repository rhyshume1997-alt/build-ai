> **EXAMPLE OUTPUT.** Skill run on `tests/clean-sample.diff` (fictional).

# Review: feature/search-fixed (1 file, +9/-0)
Verdict: **OK with nits**
Pre-pass: scan_diff.py (0 leads)

## Security findings
None found in the reviewed lines. Query is parameterised, output goes through an auto-escaped template, secret comes from the environment.

## PR findings
- P1 (nit) — `os.environ["STRIPE_KEY"]` crashes at import if unset; fine if intentional, otherwise fail with a clear message.
- P2 (tests) — add a test with `q` containing `'` and `%`.

## Not checked / limits
- `results.html` template not in the diff; confirm it does not use `|safe` on `q`.
"No issues found in what was reviewed" is not the same as "secure".
