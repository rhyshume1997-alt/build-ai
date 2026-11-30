# Claude Code notes for this repo

This repository is a public catalogue of sellable Agent Skills. One skill is released per day under `skills/`.

## If you are asked to publish a skill to a website

Read [docs/WEBSITE-HANDOFF.md](docs/WEBSITE-HANDOFF.md) first. This repo does not contain, and should not modify, any website repository. Produce a ready-to-paste page section or a patch the user can apply in the website repo themselves.

## If you are asked to add or edit a skill here

- Follow the [Agent Skills specification](https://agentskills.io/specification): `SKILL.md` must start with YAML frontmatter, and `name` must match the skill directory name (lowercase letters, numbers, and single hyphens only).
- Keep the file named exactly `SKILL.md` (that capitalisation matters on Linux).
- Put a human README beside it: who it is for, use cases, how to offer it as a service, compatibility, and inspiration links.
- Do not invent firms, emails, prices, hours saved, rankings, or customer results.
- Do not send emails, submit forms, take payments, or push to a client's live site unless the user has explicitly approved that exact action.
- When you add a newly released skill, update the Released skills table in `README.md`. Do not publish the private 30-day backlog in this repo.

## Installing a skill locally

Copy `skills/<NN>-<slug>/` to `.claude/skills/<slug>/` or `~/.claude/skills/<slug>/`, keeping `SKILL.md` at the top of that folder. You may drop the numeric prefix in the installed folder name if you also set `name` to match, or keep the folder name identical to the `name` field.
