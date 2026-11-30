# Website handoff

Use this brief with Claude Code (or another coding agent) when a new skill has been released in [rhyshume1997-alt/build-ai](https://github.com/rhyshume1997-alt/build-ai) and you want it added to a website.

This file is generic. It does not point at a specific website repository, and nothing in `build-ai` should modify a website repo directly.

## Goal

Publish the newly released skill as a public page or section so a visitor can understand it, install it, and enquire about it as a service.

## What to read

1. The skill folder: `skills/<NN>-<slug>/README.md` and `SKILL.md`.
2. The Released skills table in the root `README.md`.
3. The existing website's skill, blog, or services pattern, if the user points you at that repo.

## What to publish

From the skill README and `SKILL.md`, take only:

- Title and one-line pitch
- Who it is for
- Use cases
- What the skill does and does not do
- How to install or invoke it
- Compatibility notes (Claude Code, GitHub Copilot, Grok)
- How the service is scoped (never invent a price, a time saving, or a traffic/ranking result)
- Inspiration links that already appear in the skill README
- A link back to the GitHub skill folder

Do not paste the full `SKILL.md` instructions onto a marketing page if a short summary will do. Link to the GitHub file for the installable source.

## Rules

- Do not invent case studies, testimonials, client names, percentages, or guaranteed outcomes.
- Do not mention businesses or brands that are not already in the provided copy.
- Do not change how any contact, quote, or grants form sends mail, and do not submit any form while preparing the page.
- Keep a clear "draft / human approval" note on any service that sends messages or edits a live site.
- Match the website's existing typography and layout; do not add a new design system.
- Open a pull request or give the user a patch in the website repo. Do not deploy or merge unless the user has asked for that exact step.

## Suggested page outline

1. Skill name and one-line pitch
2. Who it is for
3. What you get (audit, drafts, checklist — as described)
4. How to use the skill yourself
5. How to hire it as a service (scope by pages, enquiries, or jobs; price left blank or taken from the user)
6. Compatibility
7. Link to the GitHub source

## After publishing

Tell the user the page path, what was copied from the skill, and anything you left out because it was not in the source.
