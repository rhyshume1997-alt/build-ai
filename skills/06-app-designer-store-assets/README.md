# App Designer, Paywall and Store Assets

Day 6 of the [build-ai](https://github.com/rhyshume1997-alt/build-ai) skill series.

A portable Agent Skill that designs or rewrites app screens, a transparent paywall, and App Store or Play Store listing assets from the product's real features. Pricing and plan ideas are labelled as test candidates. No fake reviews or ratings.

## Who it is for

- Indie and small product teams shipping an iOS or Android app
- Developers who can build the app but want a repeatable pass on onboarding, paywall, and listing copy
- Agencies offering app-store creative and monetisation setup as a service

## Use cases

- First paywall structure and copy for a subscription or one-off unlock
- Onboarding and core-screen hierarchy before a TestFlight or Play rollout
- App Store or Play listing draft and screenshot plan
- A cleanup after a store rejection, starting from the actual rejection text

## What it does not do

- It does not guarantee conversion, LTV, or approval
- It does not invent ratings, reviews, or download counts
- It does not recommend hidden-trial or deceptive toggle paywalls
- It does not submit the listing or ship the binary without approval

## How to use it

1. Copy this folder to `.claude/skills/06-app-designer-store-assets/` and keep `SKILL.md` at the top.
2. Provide the product, free vs paid features, platforms, and any existing screens or rejection notes.
3. Approve screens, paywall, and listing copy before anything is submitted.

## How to sell it as a service

Sell a design-and-copy pack (screens + paywall + listing) or a follow-up test plan. Scope by platform and whether you also implement in the client's codebase. Do not sell a promised conversion rate. If you quote industry research, label it as background, not as this app's results.

## Compatibility

Standard `SKILL.md` for Claude Code, GitHub Copilot Agent Skills hosts, and Grok Build (`~/.grok/skills/`). Implementation quality is highest when the agent is opened in the real app repo.

## Inspiration

Posts and threads actually read. Author-reported revenue or conversion figures in those posts were not independently verified and are not repeated here as facts:

- [r/iosdev: a Claude Code "Growth Expert" skill for subscription and paywall decisions, meant to inform tests, not replace them](https://www.reddit.com/r/iosdev/comments/1rqr0oj/i_built_a_claude_code_growth_expert_skill_to_help/)
- [r/iosdev: discussion of Apple rejecting toggle paywalls and transparent alternatives](https://www.reddit.com/r/iosdev/comments/1rd7bv6/apple_is_rejecting_toggle_paywalls_now/)
- [r/AppBusiness: an indie workflow where paywall and store work run as Claude Code skills](https://www.reddit.com/r/AppBusiness/comments/1usio9p/my_ios_app_is_4_months_old_and_does_944_mrr_every/)
- [r/ClaudeAI: marketing-with-Claude-Code thread that includes onboarding and paywall changes](https://www.reddit.com/r/ClaudeAI/comments/1r13luv/how_do_you_use_claude_code_for_marketing/)

This folder also includes `TESTING.md` and an `examples/` output from a fictional sample run (clearly labelled as an example, not a client result).
