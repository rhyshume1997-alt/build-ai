---
name: 05-x-content-slideshow
description: Plan and draft X (Twitter) posts, threads, and slideshow or carousel slides in the firm's real voice, then leave publishing for human approval. Use when the user asks for an X content calendar, tweet drafts, a thread, a carousel, or slideshow slides from a blog, transcript, or shipping update. Do not use for paid ads, SEO audits, or auto-posting to a live account.
---

# X Content and Slideshow

Draft a week of X posts, threads, and/or a slideshow (carousel) in a voice learned from the firm's real writing. Everything stays in draft until a person approves and posts it.

## Rules

- Do not invent customer results, metrics, news, or quotes.
- Do not auto-post, schedule, or thread-publish unless the user has explicitly approved that exact post (or set of posts). Default is drafts only.
- Learn voice from writing the user supplies (posts, emails, a voice note). If they supply none, write plainly and say the voice is generic until they add examples.
- Do not scrape a private account or bypass login walls.
- Do not attack competitors or invent controversy.
- Keep slideshow slides short. Cap body copy so the slide can be read at a glance.
- If a draft would need a fact you do not have, mark the gap instead of filling it.

## Inputs to collect first

1. The account or brand, and whose voice to use.
2. Five to ten example posts or emails that already sound right (or a short "do / don't" list).
3. Goal for this batch: awareness, enquiries, hiring, shipping updates, etc.
4. Source material: a blog post, transcript, feature list, or git log of real work.
5. Formats wanted: single posts, a thread, a slideshow, or a mixed week.
6. Constraints: topics to avoid, words they never use, whether links are allowed, approval path.

## Workflow

### 1. Build a short voice card

From the supplied examples, note:

- Typical length and rhythm
- Phrases they use and phrases they hate
- How they hook (question, result, story, plain statement)
- Whether they use threads, lists, or single posts

Save this as a short voice card in the output. Do not invent a personality they do not have.

### 2. Mine real source material

List facts you are allowed to use. If the source is a git log or changelog, pick changes a customer would notice, not internal refactors. If the source is a transcript or blog, extract claims that are actually in the text.

### 3. Draft singles and threads

For each post:

- One idea
- A hook in the first line
- Proof or detail from the source
- A close (question, invitation, or stop). No hard sell unless the user asked for one.

Label anything that still needs a fact check. Offer alternatives for hooks rather than dumping twenty weak posts.

### 4. Draft a slideshow (if requested)

Treat the slideshow as structured data first, not as a pretty picture. Use [references/slide-spec.md](references/slide-spec.md) and fill JSON-like slide objects:

- Slide 1: hook (what this is, why it matters)
- Middle slides: one point each
- Last slide: a single next step

Then optionally render slides from [assets/carousel-template.html](assets/carousel-template.html). Keep typography consistent. Do not cram paragraphs onto a slide. If you cannot export PNGs in this environment, leave the HTML and slide JSON for the user or a designer.

Give the user two or three of their best previous posts or slides as the quality bar when they have them.

### 5. Assemble a review pack

Produce a week's calendar or a single-piece pack:

- Date or slot (if they asked for a calendar)
- Format (single, thread, slideshow)
- Draft text or slide JSON
- Source fact
- Status: **draft — awaiting approval**

Do not schedule or post.

## Output

1. **Voice card** (and what you still need)
2. **Source facts** you used
3. **Drafts** — posts, thread, and/or slideshow
4. **Optional HTML slides**
5. **Approval list** — nothing published

## Example

User: "We shipped a drawing-upload form on our quote page. Write three X posts and a five-slide carousel. Here are six posts we liked."

You write a voice card from those six posts, then three drafts that mention only the drawing-upload form (not invented quote-time cuts). The carousel is: hook, what changed, who it is for, how to try it, CTA. All rows stay on awaiting approval.

## Edge cases

- **No examples of voice:** say so and write plainly.
- **User asks you to post now:** still show the drafts and get explicit approval for the exact text.
- **Thin source material:** ask for more facts rather than padding.
- **User wants ads or SEO:** switch to those skills.

## Tool notes

- **Claude Code:** copy this folder to `.claude/skills/<folder-name>/` and keep the file named exactly `SKILL.md`. Invoke with `/` plus the frontmatter `name`, or just describe the task.
- **GitHub Copilot / Agent Skills hosts:** place the folder under `.github/skills/<folder-name>/` (or the path your host loads).
- **Grok Build:** drop the folder into `~/.grok/skills/`.

See `TESTING.md` for a worked run on a fictional sample, and `examples/` for labelled example output. Those files are not client results.
