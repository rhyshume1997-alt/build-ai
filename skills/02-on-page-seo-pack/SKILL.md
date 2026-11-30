---
name: 02-on-page-seo-pack
description: Run a technical and on-page SEO audit of an existing website or page, covering titles, meta descriptions, headings, internal links, canonicals, schema, image alt text, thin content, and search intent match. Use when the user asks for an SEO audit, on-page SEO, technical SEO, title tag review, internal linking, schema markup, or a crawl of classic search issues. Do not use for AI-search findability, GEO, or "can assistants read this site" checks — that is the AI Findability Audit skill.
---

# On-Page and Technical SEO Pack

Audit a site or a set of pages for classic search-engine on-page and technical issues. Produce an evidence-backed fix list. This skill is complementary to `01-ai-findability-audit`: leave robots/AI-crawler access, assistant prompt tests, and "questions a customer would ask an AI" to that skill unless the user explicitly asked for both.

## Rules

- Only report what you actually fetched or opened. If a check is blocked, say so.
- Do not invent rankings, traffic, keyword volumes, backlink counts, or "this will get you to page one" claims.
- Do not invent keyword research figures. If you have no Search Console or keyword tool data, mark volumes as unknown and work from the page's visible language and the user's stated services.
- Do not submit contact, quote, or other forms.
- Do not push fixes to a live site or open a client pull request unless the user has explicitly approved that exact action. Default: audit, then draft fixes locally.
- Do not generate thin or mass-produced blog posts as an SEO fix.
- If the user also wants an AI findability / GEO audit, say so and run or point to `01-ai-findability-audit` separately. Do not duplicate that report here.

## Inputs to collect first

1. The site URL, and whether this is live or staging.
2. The pages or section to audit (or "sample the main service pages").
3. The town or country the firm wants to be found in, if relevant.
4. The main services or products, in the firm's words.
5. Optional: Google Search Console or PageSpeed data the user can export. If none is provided, skip those checks and say so.
6. Whether you should only audit, or also draft on-page fixes (still not live unless approved).

## Workflow

### 1. Scope the sample

Do not crawl an entire large site unless the user asked and the toolset allows it. Default sample:

- Homepage
- Contact or enquiry page (read it; do not submit)
- One page per main service
- Any blog or resource page the user flags
- One 404 test (`/this-page-should-not-exist-seo-check`) to see the error page

List every URL you will open before you start.

### 2. Technical checks (site-wide)

For the host you were given:

- Homepage HTTP status and redirect chain (`http` vs `https`, `www` vs bare domain). Record the final canonical host.
- Whether pages in the sample return 200, redirect, or error.
- Canonical link on each sample page, and whether it matches the URL you opened.
- `hreflang` only if present; do not invent a multilingual setup.
- Duplicate title or meta description across the sample.
- Broken internal links you actually clicked or requested in the sample (do not invent a sitewide broken-link count).
- XML sitemap and robots.txt only as they affect indexation of these pages (for example a `noindex` or a Disallow that hides a service page). Deeper AI-crawler analysis belongs in the Findability skill.
- Basic performance notes only if you have PageSpeed or equivalent output, or if the HTML you fetched is obviously extremely heavy. Do not invent Core Web Vitals scores.

See [references/on-page-checklist.md](references/on-page-checklist.md).

### 3. On-page checks (per page)

For each sampled page, record:

- Title tag, length, and whether it names the service and (if relevant) the location, without stuffing.
- Meta description: present, unique, accurate. Do not treat it as a ranking lever; treat it as a snippet.
- H1: one clear H1, aligned with the title and the actual page content.
- Heading hierarchy (H2/H3): useful sections, not keyword stuffing.
- Opening paragraph: does it state who the page is for and what is offered, in plain language?
- Search intent match: informational vs commercial vs local. Say whether the page answers that intent or talks past it.
- Thin or duplicated content: short pages that add no unique detail, or boilerplate repeated across service pages.
- Images: meaningful alt text where the image carries information; flag empty or file-name-only alt on important images.
- Internal links: links to related services, contact, or proof pages. Flag orphan-feeling service pages with no path from the homepage nav.
- Structured data: types actually present (Organization, LocalBusiness, Service, Article, FAQPage, BreadcrumbList, etc.), obvious errors, and contradictions with visible content. Only recommend schema you can fill from confirmed facts.

### 4. Intent and content gaps (no invented volumes)

From the firm's stated services and the pages you opened, list the queries a customer would reasonably type (for example "aluminium fabrication in [town]" if that is what they do). For each, say whether a sampled page targets it clearly, weakly, or not at all, and quote or link the evidence.

Do not attach search volumes unless the user provided them from a named tool export.

### 5. Fix list

Prioritise changes that are specific and implementable:

- Unique, accurate titles and H1s
- Honest meta descriptions
- Service pages that actually describe the work, materials, area, and how to enquire
- Internal links from the homepage and nav to every service you care about
- Alt text and heading cleanup
- Canonical and redirect fixes
- Schema that matches visible, confirmed facts

Do not recommend buying backlinks, spun content, or guaranteed ranking packages.

If asked to implement, apply fixes on a local branch or as a file-by-file change list. Do not deploy without explicit approval.

## Output

Use [references/report-template.md](references/report-template.md) and include:

1. **Scope** — URL, date, pages opened, data you did not have.
2. **Technical findings** — redirects, canonicals, indexation issues, broken links you verified.
3. **Page table** — one row per sampled page (title, H1, intent, issues).
4. **Content and intent gaps** — queries and whether a page answers them.
5. **Schema notes** — types found, errors, safe additions.
6. **Prioritised fix list** — priority, effort (low/medium/high, not hours unless measured), evidence, suggested change.
7. **Out of scope** — AI findability (point to skill 01), keyword volumes you did not have, backlink analysis you did not run.

## Example

User: "Do an on-page SEO audit of https://example-fabrication.example for a Glasgow metal shop."

You open the homepage and two service pages. You find a 301 from `http` to `https`, a homepage title that only says "Home", two service pages sharing the same meta description, and no H1 on the contact page. You do not invent that they rank for "metal fabricators Glasgow". The fix list starts with unique titles and H1s that name the actual services on each page, then internal links from the homepage.

## Edge cases

- **Site is down or blocked:** report the error and stop.
- **Very large site:** sample and say it is a sample.
- **User asks you to guarantee rankings:** refuse the guarantee and stay with evidence and fixes.
- **User asks for AI Overview / ChatGPT visibility:** hand off to `01-ai-findability-audit`.

## Tool notes

- **Claude Code:** copy this folder to `.claude/skills/<folder-name>/` and keep the file named exactly `SKILL.md`. Invoke with `/` plus the frontmatter `name`, or just describe the task.
- **GitHub Copilot / Agent Skills hosts:** place the folder under `.github/skills/<folder-name>/` (or the path your host loads).
- **Grok Build:** drop the folder into `~/.grok/skills/`.

See `TESTING.md` for a worked run on a fictional sample, and `examples/` for labelled example output. Those files are not client results.
