# Claude Code notes for this repo

This repository is a public catalogue of sellable Agent Skills. Skills are released under `skills/<NN>-<slug>/`.

The public website for these skills is **[Build AI Here](https://buildai.here/)**. New skills should be published in the **Library** at [https://buildai.here/library](https://buildai.here/library). Do not publish skills to rhyshume.co.uk or to any other site unless the user explicitly names a different target.

## Merge and publish a newly released skill to the Library

This repo (`rhyshume1997-alt/build-ai`) is the skill catalogue. It is not the website. When the user wants new skills on the site, follow [docs/WEBSITE-HANDOFF.md](docs/WEBSITE-HANDOFF.md) and use the ready-to-paste prompt at the bottom of that file.

Short process:

1. Pull the latest `main` of [rhyshume1997-alt/build-ai](https://github.com/rhyshume1997-alt/build-ai).
2. List `skills/` and compare with the Released skills table in `README.md`. Note every skill not yet in the Library.
3. Validate each new skill before publishing:
   - The installable file is named exactly `SKILL.md` (that capitalisation matters on Linux).
   - `SKILL.md` starts with YAML frontmatter. `name` and `description` are present.
   - `name` is lowercase letters, numbers, and single hyphens only, and matches the skill directory name.
   - `description` says what the skill does and when to use it, including trigger language and a negative boundary where useful.
   - A human `README.md` exists beside it.
4. Confirm which git repository deploys to `buildai.here` (the live site is Next.js on Vercel; the website repo was not identified from the public pages). Then add or update Library entries there using only the skill README and frontmatter. Match the existing Library patterns described in the handoff doc.
5. Open a pull request or give the user a patch in the website repo. Do not deploy, merge, or change form routing unless the user asked for that exact step. Do not edit rhyshume.co.uk.

## If you are asked to add or edit a skill here

- Follow the [Agent Skills specification](https://agentskills.io/specification).
- Keep the file named exactly `SKILL.md`.
- Put a human README beside it: who it is for, use cases, how to offer it as a service, compatibility, and evidence or inspiration links you actually have.
- Do not invent firms, emails, prices, hours saved, rankings, or customer results.
- Do not send emails, submit forms, take payments, pause ads, or push to a client's live site unless the user has explicitly approved that exact action.
- When you add a newly released skill, update the Released skills table in `README.md`. Do not publish the private 30-day backlog in this repo.

## Installing a skill locally

Copy `skills/<NN>-<slug>/` to `.claude/skills/<NN>-<slug>/` or `~/.claude/skills/<NN>-<slug>/`, keeping `SKILL.md` at the top of that folder. You may drop the numeric prefix in the installed folder name only if you also change the frontmatter `name` to match.
