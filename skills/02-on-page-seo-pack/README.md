# On-Page and Technical SEO Pack

Day 2 of the [build-ai](https://github.com/rhyshume1997-alt/build-ai) skill series.

A portable Agent Skill that audits a website for classic on-page and technical SEO issues (titles, headings, internal links, canonicals, schema, alt text, thin content, intent match) and writes a prioritised fix list. It is complementary to [AI Findability Audit](../01-ai-findability-audit/): this pack covers traditional search on-page work, not AI-assistant findability or GEO.

## Who it is for

- Website builders and agencies offering SEO audits as a service
- Small trades, engineering, and local firms that need service pages search engines can understand
- Developers who want a repeatable checklist before changing titles, schema, or internal links

## Use cases

- A first technical/on-page audit of a client site
- A re-check after a redesign or domain move
- Drafting title, H1, internal-link, and schema fixes on a branch
- Pairing with the Day 1 findability audit when a client wants both classic SEO and AI-search readiness

## What it does not do

- It does not guarantee rankings, traffic, or keyword volumes
- It does not run a backlink or "AI citation" study
- It does not replace Google Search Console data you do not have
- It does not submit forms or deploy live-site changes without approval

## How to use it

1. Copy this folder to `.claude/skills/02-on-page-seo-pack/` and keep `SKILL.md` at the top.
2. Ask: "Run an on-page SEO audit of https://example.com for a [type of firm] in [town]."
3. Review the report. Approve any implementation or deploy separately.

## How to sell it as a service

Offer a scoped audit (named pages or a sample of service pages) with an optional implementation pass and a re-audit after changes go live. Price from the number of pages and whether implementation is included. Do not sell guaranteed positions or invented traffic lifts. If the client also wants AI-search visibility, sell it as a companion to the Findability Audit, not as a duplicate.

## Compatibility

See the skill body. Works as a standard `SKILL.md` in Claude Code, GitHub Copilot Agent Skills hosts, and Grok Build (`~/.grok/skills/`).

## Inspiration

Posts and threads actually read while ranking this series. These are not sales figures, and they are not sources to copy from verbatim:

- [r/ClaudeCode: SEO consultant skill with sub-agents and scripts](https://www.reddit.com/r/ClaudeCode/comments/1rlkbmx/my_new_claude_skill_seo_consultant_13_subagents/)
- [r/ClaudeCode: Claude SEO plugin update](https://www.reddit.com/r/ClaudeCode/comments/1s86gzv/claude_seo_just_got_a_massive_update_google_apis/)
- [r/ClaudeAI: 12 open-source SEO skills](https://www.reddit.com/r/ClaudeAI/comments/1r0kung/i_built_12_seo_skills_for_claude_code_open_source/)
- [r/ClaudeAI: 11 production SEO skills](https://www.reddit.com/r/ClaudeAI/comments/1skc1h5/opensourced_11_claude_skills_for_seo_page_audits/)
- [r/SaaS: founder selling a 14-skill SEO pack as a one-off product (listed price, no sales volume stated)](https://www.reddit.com/r/SaaS/comments/1x5qvzv/im_experimenting_with_selling_claude_skills/)
- [X: claude-seo described as a structured audit workflow for Claude Code](https://x.com/tim_tom34325/status/2114536775406293055)

This folder also includes `TESTING.md` and an `examples/` output from a fictional sample run (clearly labelled as an example, not a client result).
