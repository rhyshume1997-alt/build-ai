# Meta and Google Ads Manager

Day 3 of the [build-ai](https://github.com/rhyshume1997-alt/build-ai) skill series.

A portable Agent Skill that reviews Google Ads and Meta Ads from real exports or API data, flags wasted spend, and drafts pause, budget, negative-keyword, and copy changes. Nothing goes live until a person approves the exact change.

## Who it is for

- Freelancers and small agencies who already manage paid traffic and want a repeatable weekly review
- Founders who can export ads data and want a first-pass waste check
- Developers wiring Claude Code or Copilot to ads reporting, with a human still on the trigger

## Use cases

- A weekly search-term and campaign review
- Drafting RSAs or Meta primary text from the real offer
- Building a change log before a human applies pauses or negatives
- Checking whether the landing page matches the ad before spending more

## What it does not do

- It does not invent ROAS or conversion quality
- It does not pause or publish ads on its own
- It does not treat platform conversions as good leads without CRM or sales context
- It does not log into an ads account with a password

## How to use it

1. Copy this folder to `.claude/skills/03-meta-google-ads-manager/` and keep `SKILL.md` at the top.
2. Export the date range from Google Ads and/or Meta, and point the agent at the files plus the landing page URL.
3. Review the change log. Approve or reject each row before anything is applied in the ads account.

## How to sell it as a service

Sell a recurring review (weekly or monthly) plus optional implementation you apply only after sign-off. Scope by number of accounts, platforms, and whether you also fix the landing page. Do not promise a ROAS or "we will cut wasted spend by X%" unless you are reporting a change you have already measured in that account. Keep write access staged and logged.

## Compatibility

Standard `SKILL.md` for Claude Code, GitHub Copilot Agent Skills hosts, and Grok Build (`~/.grok/skills/`). If an official Google or Meta MCP is connected, still draft changes first and require approval before any write.

## Inspiration

Posts and threads actually read. No sales volumes were verified:

- [r/PPC: using Claude Code and Codex to manage Google and Meta Ads, with human-approved write access](https://www.reddit.com/r/PPC/comments/1sy40pq/my_experience_using_claude_code_codex_to_actually/)
- [r/ClaudeAI: setting up Google and Facebook ads with Claude Code, still pasting into the platforms by hand](https://www.reddit.com/r/ClaudeAI/comments/1r13luv/how_do_you_use_claude_code_for_marketing/)
- [X: a free Claude skill pack mapped across paid-traffic stages](https://x.com/spect3ral/status/2113011992751435842)
- [X: practitioner saying they run client Google and Meta Ads with Claude Code agents](https://x.com/brainzcode/status/2109338702098931782)
- [X: open-source skills for SEO, Google Ads and Meta Ads, with human approval for wasted-spend actions](https://x.com/akashsairaja/status/2123053612372996492)
- [X: Google Ads MCP described as read-only reporting; Meta campaign drafts paused until a human goes live](https://x.com/theagenticdaily/status/2111904784311800306)

This folder also includes `TESTING.md` and an `examples/` output from a fictional sample run (clearly labelled as an example, not a client result).
