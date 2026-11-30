# X Content and Slideshow

Day 5 of the [build-ai](https://github.com/rhyshume1997-alt/build-ai) skill series.

A portable Agent Skill that drafts X posts, threads, and slideshow/carousel slides in a voice learned from the firm's real writing. Drafts wait for approval. It does not auto-post and it does not invent results.

## Who it is for

- Founders and marketers who want a week's drafts without sounding like generic AI
- Agencies offering content as a service who need a repeatable voice-and-approval workflow
- Builders who want a carousel as structured slides (then HTML or PNGs), not a one-off image prompt

## Use cases

- A week of X drafts from a shipped feature, blog post, or transcript
- A thread or carousel that stays faithful to source facts
- Building a short voice card from posts the client already likes
- Rendering a simple HTML slideshow template for design or export

## What it does not do

- It does not publish or schedule posts unless the user approves the exact text
- It does not invent metrics or customer quotes
- It does not run ads or SEO work
- It does not promise that a slideshow will go viral

## How to use it

1. Copy this folder to `.claude/skills/05-x-content-slideshow/` and keep `SKILL.md` at the top.
2. Provide example posts plus the source material (what actually shipped or what was said).
3. Approve each draft before it is posted.

## How to sell it as a service

Sell a weekly or monthly draft pack (posts + optional carousel) with a short revision round. Scope by number of posts and whether you also produce slide images. Do not sell guaranteed reach or follower growth. Keep a written approval step so nothing goes out in the client's name unreviewed.

## Compatibility

Standard `SKILL.md` for Claude Code, GitHub Copilot Agent Skills hosts, and Grok Build (`~/.grok/skills/`).

## Inspiration

Posts and threads actually read. Promotional download or revenue claims in those posts were not independently verified:

- [r/ClaudeAI: 13 open-source social skills, including a carousel writer and X/Twitter support](https://www.reddit.com/r/ClaudeAI/comments/1s2ds95/i_open_sourced_13_claude_code_skills_that_help/)
- [r/ClaudeAI: how to use Claude for carousels — structured slide data, then render PNGs](https://www.reddit.com/r/ClaudeAI/comments/1xj6dyo/how_to_use_claude_for_carousels/)
- [r/ClaudeAI: marketing skills including tweet threads and note-to-carousel](https://www.reddit.com/r/ClaudeAI/comments/1tbaesy/20_claude_skills_for_marketing_launch_and_sales/)
- [r/ClaudeAI: a skill that turns a blog or transcript into ready-to-edit social posts, with a paid variant mentioned by the author](https://www.reddit.com/r/ClaudeAI/comments/1w37izy/i_built_a_free_claude_skill_that_turns_one_blog/)
- [X: a Claude skill given away as part of a TikTok slideshow workflow](https://x.com/jakecastilloooo/status/2112203908256768509)
- [X: a Content Calendar Generator described as a free Claude skill](https://x.com/DavidBaum/status/2094682036673949900)

This folder also includes `TESTING.md` and an `examples/` output from a fictional sample run (clearly labelled as an example, not a client result).
