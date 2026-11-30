---
name: 04-landing-page-converter
description: Rebuild or audit a marketing landing page from the firm's real offer, proof, and competitor pages, then produce clear variations for a human to choose. Use when the user asks to convert a landing page, improve homepage conversion, rewrite a hero or CTA, or turn a weak brochure site into a focused landing page. Do not use for SEO crawls, ads account changes, or organic social posts.
---

# Landing Page Converter

Turn a weak or generic landing page into a clearer page (or a set of variations) that a stranger can understand in a few seconds. Use only the firm's real offer, proof, and constraints. Present options; do not deploy without approval.

## Rules

- Do not invent testimonials, client names, metrics, awards, or "trusted by" logos.
- Do not invent prices, guarantees, or time savings.
- Do not copy a competitor's copyrighted copy or unique visual assets. You may note their structure (what they lead with, what proof they show).
- Do not submit forms on the current page or a competitor page.
- Do not publish or deploy the new page unless the user has approved that exact step.
- One primary call to action per page, unless the user has a documented reason for two.
- If you do not know who the customer is, stop and ask before rewriting the hero.

## Inputs to collect first

1. The current page URL, or a local file / screenshot.
2. Who the page is for, and the one action they should take (enquire, book, start a trial, buy).
3. The real offer: what they do, for whom, in what area, on what terms.
4. Proof the firm can stand behind (projects, photos, quotes they already have permission to use, years in trade only if true).
5. Optional: two or three competitor or reference URLs, and any ad or email copy that already sends traffic here.
6. Constraints: brand colours, must-keep sections, legal or claims they cannot make, stack (HTML, Webflow, WordPress, etc.).

## Workflow

### 1. Diagnose the current page

Open the page (and, if provided, the ad or post that sends traffic to it). Record:

- Five-second test: can a cold visitor say who it is for, what they get, and what to do next?
- How many competing CTAs appear above the fold and in the nav?
- Is there proof near the first CTA, or only decoration?
- Does the hero language match the traffic source?
- Mobile friction you can actually see (tiny tap targets, form fields, pop-ups). Do not invent analytics unless an export was provided.
- Generic AI or brochure wording that could belong to any firm.

Use [references/page-outline.md](references/page-outline.md) as the target structure.

### 2. Gather voice and proof

Pull phrases from materials the firm already uses: the current site, emails, reviews they supplied, call notes. Prefer the customer's words for the problem. List proof items and mark any that are missing or unconfirmed. If proof is thin, say so; do not fabricate it.

### 3. Competitor structure (optional)

If reference URLs were given, open them and note only structure: what the H1 promises, where proof sits, what the CTA says, what they omit. Do not scrape or reproduce distinctive copy.

### 4. Write variations

Produce two or three page variations, not fifteen. Typical useful split:

- **Direct:** service + place + clear next step
- **Problem/outcome:** customer language first, then the offer
- **Proof-led:** a real project or process, then the CTA

Each variation includes:

- Hero: headline, subhead, primary CTA, supporting visual note (describe; do not fake a photo of a project they did not do)
- Proof close to the CTA
- Sections in a sensible order (offer, how it works, proof, objections, contact)
- A single primary CTA label, reused consistently
- Form or contact notes only if the current site already has a method; do not change how forms send mail

Also list what you deliberately left out.

### 5. Build or markup

If the user wants a build, implement the chosen variation in their stack (or as clean HTML they can paste). Match existing typography if a site already exists. Keep the markup simple and readable. See [references/variation-brief.md](references/variation-brief.md).

If they have no analytics, add a note that they should measure one change at a time after launch. Do not invent a conversion rate.

## Output

1. **Diagnosis** of the current page (five-second test, CTAs, proof, mismatches).
2. **Proof inventory** — what is confirmed, what is missing.
3. **Two or three variations** — copy and section outline for each, plus a recommendation with reasons.
4. **Build** (if requested) of the chosen variation, ready for review.
5. **Launch notes** — what to check on mobile, what must be approved before go-live, what not to claim.

## Example

User: "This metal shop homepage is not getting enquiries. They fabricate staircases and balustrades in Glasgow. They have photos of three completed jobs."

You find a hero that says "Quality you can trust" and three CTAs (Shop, Blog, Contact). You do not invent a 40% enquiry lift. Variation A leads with "Staircases and balustrades fabricated in Glasgow" and a single "Request a quote" button, with the three real job photos beside it. You wait for the user to pick a variation before building.

## Edge cases

- **No proof at all:** write an honest page and list the proof they should collect. Do not write fake reviews.
- **Traffic/message mismatch:** fix the hero to match the ad or say the ad should change; do not ignore the mismatch.
- **User wants SEO or ads work:** point to those skills; only fix the page here.
- **User wants you to guarantee conversions:** refuse the guarantee.

## Tool notes

- **Claude Code:** copy this folder to `.claude/skills/<folder-name>/` and keep the file named exactly `SKILL.md`. Invoke with `/` plus the frontmatter `name`, or just describe the task.
- **GitHub Copilot / Agent Skills hosts:** place the folder under `.github/skills/<folder-name>/` (or the path your host loads).
- **Grok Build:** drop the folder into `~/.grok/skills/`.

See `TESTING.md` for a worked run on a fictional sample, and `examples/` for labelled example output. Those files are not client results.
