# Website handoff — Build AI Here Library

Use this when a new skill has been released in [rhyshume1997-alt/build-ai](https://github.com/rhyshume1997-alt/build-ai) and you want it added to the public Library on **[Build AI Here](https://buildai.here/)**.

**Publish target:** [https://buildai.here/library](https://buildai.here/library)

**Not the target:** rhyshume.co.uk, or any other Rhys Hume site. The live Build AI Here footer includes a "Work with Rhys" link to rhyshume.co.uk. Leave that chrome alone unless the user explicitly asks to change it. Do not add skills, pages, or downloads there.

This `build-ai` catalogue repo must not modify the website repo directly from here. No secrets belong in this file or in any prompt you paste.

## What the live Library looks like

Checked on the live site (30 November 2026, Europe/London). Do not invent extra structure beyond this.

- The homepage, [https://buildai.here/](https://buildai.here/), describes a Library of ready-made skills you can copy into your own AI tools, with free and paid items in one list, distinguished by a price tag. It also states the site standard: every number is real or labelled as an example; no borrowed logos, invented counts, or screenshots of someone else's results.
- The Library itself is at [https://buildai.here/library](https://buildai.here/library). The heading is "Take what helps you." The page lists **Skills, tools, guides and videos in one list**. When checked, the counts were "5 skills", "2 tools", "None yet" for Guides, and "None yet" for Videos, under an "Everything" list.
- Skill cards on that list use a consistent shape: type (**Skill**), a price tag (**Free**, **Paid · price to be confirmed**, or **Price not set**), a status line (for example "Early version, not yet tested"), the title, **Who it is for**, and **What it does**.
- Some listed skills also include a **To use it** line with a Claude Code path such as `.claude/skills/<slug>/SKILL.md`, plus **Copy skill** and **Download SKILL.md** actions. Those downloads are served from `/skills/<slug>/SKILL.md` on this host (for example `/skills/workflow-gap-finder/SKILL.md`).
- Some items have a dedicated page under `/library/<slug>` (observed: `/library/outlook-follow-up-agent` and `/library/website-design-director`). Others appear only as list cards (a `/library/workflow-gap-finder` URL returned 404 when checked). Tools in the same list can live on their own routes, such as `/design-studio` and `/workflow-studio`, rather than under `/library/`.
- The live site is **Next.js on Vercel** (visible from response headers). No public sitemap or robots.txt was found (`/sitemap.xml` and `/robots.txt` returned 404). The git repository that deploys the site was **not** identified from the public pages.

## Confirm before you edit

Before changing any website files, confirm with the user (or by opening the project they point you at):

1. Which git repository deploys to `https://buildai.here/`.
2. How a new Library skill is added in that codebase (list card only, a `/library/<slug>` detail page, a `/skills/<slug>/SKILL.md` download, or a combination). Match an existing skill of the same kind rather than inventing a new pattern.
3. How the site is deployed (headers show Vercel + Next.js; confirm the project, production branch, and whether you should only open a pull request).

If any of that is still unclear, stop and ask. Do not guess at folder names, CMS entries, or environment variables.

## Step-by-step process

1. **Pull the latest skills.** Clone or pull `https://github.com/rhyshume1997-alt/build-ai` on branch `main`. Read the Released skills table in `README.md` and list every folder under `skills/`.
2. **Diff against the Library.** Open [https://buildai.here/library](https://buildai.here/library) and note which skills are already listed. The work is only the missing ones (or a refresh if a README has changed).
3. **Validate frontmatter** for each skill you will publish:
   - File is named exactly `SKILL.md`.
   - The file starts with `---` YAML frontmatter containing `name` and `description`.
   - `name` matches the parent directory (lowercase letters, numbers, single hyphens; no leading, trailing, or doubled hyphens).
   - `description` is non-empty and describes both what the skill does and when to use it.
   - If validation fails, fix it in `build-ai` (or report it) before copying claims onto the site.
4. **Add the Library entry** in the confirmed website repo, matching existing cards and (if used) detail pages. Take from the skill `README.md` and frontmatter only:
   - Title and one-line pitch
   - Who it is for
   - What it does, and what it does not do
   - How to use or install it (for Claude Code, a `.claude/skills/<slug>/SKILL.md` path, consistent with existing cards)
   - Compatibility (Claude Code, GitHub Copilot, Grok) where the Library already shows that kind of note
   - A price tag that follows existing labels. If no price has been agreed, use an existing unset label such as **Price not set** — do not invent a figure
   - A status line that is honest (for example "Early version, not yet tested") unless the user has provided real test evidence
   - A link to the GitHub skill folder in `rhyshume1997-alt/build-ai`
   If the existing pattern also serves a downloadable `SKILL.md`, add `/skills/<slug>/SKILL.md` in the same way neighbouring skills do. Do not paste the full instruction body onto the list card if a short "What it does" will do; the download or GitHub file can carry the full skill.
5. **Match the existing site.** Follow the Library's typography and layout. Do not add a new design system. Do not change footer links, including the "Work with Rhys" link. Do not change how any contact or other form sends mail. Do not submit any form while you work. Keep the site standard: no invented numbers, borrowed logos, or screenshots of someone else's results.
6. **Ship a reviewable change.** Open a pull request or give the user a patch in the website repo. Do not merge, deploy, or publish live unless the user asked for that exact step.
7. **Report back.** Tell the user the Library URL, any new `/library/<slug>` or `/skills/<slug>/SKILL.md` paths, which skills were added, what was copied from source, and anything left out because it was not in the source.

## Rules

- Publish only to the Build AI Here Library, not to rhyshume.co.uk.
- Do not invent case studies, testimonials, client names, percentages, prices, or guaranteed outcomes.
- Do not mention businesses or brands that are not already in the provided copy.
- Keep a clear "draft / human approval" note on any service that sends messages, changes ads, or edits a live site.
- Do not put API keys, tokens, or other secrets in the website, the prompt, or a commit.

## Ready-to-paste prompt

Copy everything in the block below into Claude Code in the repository that deploys **https://buildai.here/** (or in a workspace that has access to it). If that website repo is not already open, ask which repo it is before editing. Also point at `https://github.com/rhyshume1997-alt/build-ai`.

```
Publish any newly released skills from https://github.com/rhyshume1997-alt/build-ai (branch main) to the Library on https://buildai.here/library.

Follow docs/WEBSITE-HANDOFF.md and CLAUDE.md in the build-ai repo.

Target: the Library section of https://buildai.here/ only. Do not publish anything to rhyshume.co.uk or any other site. Do not change the existing "Work with Rhys" footer link on buildai.here.

Steps:
1. Confirm which git repo deploys to https://buildai.here/ (the live site is Next.js on Vercel). If you are not already in that repo, stop and ask. Also confirm how a new Library skill is added: a list card on /library, a /library/<slug> detail page, a /skills/<slug>/SKILL.md download, or a combination — match an existing skill of the same kind. Confirm whether I want only a pull request, or also a deploy.
2. Pull or fetch the latest build-ai main.
3. List every folder under skills/ and compare with the Released skills table in its README.md.
4. Compare that list with what is already on https://buildai.here/library. Only add the missing ones (or refresh a page if I ask).
5. For each skill you will publish, validate SKILL.md: exact filename SKILL.md, YAML frontmatter with name + description, name matches the skill directory, description says what it does and when to use it. Stop and tell me if a skill fails validation.
6. Add each new skill to the Library using only that skill's README.md and frontmatter. Match existing cards: type Skill, a price tag, a status line, title, Who it is for, and What it does. Add To use it / Copy / Download SKILL.md (and /skills/<slug>/SKILL.md) or a /library/<slug> page only when neighbouring skills already use that pattern. If no price is agreed, use an existing unset label such as "Price not set". Use an honest status such as "Early version, not yet tested" unless I give real test evidence. Link back to the GitHub skill folder. Do not paste the full SKILL.md body onto the list card if a short summary will do.
7. Do not invent prices, testimonials, rankings, traffic, ROAS, or hours saved. Do not add brands that are not in the source. Keep the site standard: every number is real or labelled as an example; no borrowed logos or screenshots of someone else's results. Do not change how any form sends mail. Do not submit any form. Do not use or write any secrets.
8. Match the existing Library layout. Open a pull request or give me a patch. Do not merge or deploy unless I explicitly ask.

When you finish, list the skills added, the Library URLs, any new download or detail paths, and anything you left out because it was not in the source.
```
