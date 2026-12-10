# Changelog

Changes to the repo itself. For changes to free tiers (new providers, models moving to paid, tiers ending) see [changelog/free-tier-changes.md](changelog/free-tier-changes.md).

## 2026-12-10: Launch

- 89 verified providers (32 permanent free tiers, 29 with renewing credits, 28 one-time trials) and 458 free model routes, plus 10 local runners
- A page for every provider: limits, sign-up friction, base URLs, every free model ID, curl + Python + Claude Code snippets
- 11 new providers verified on their official pages: AnyAPI, NovAI, Synap, BlockRun, Merkium, Munito AI, Logfare, BeatAPI, KRAFTON Raon, Mixedbread, Wallaby
- Removed providers that hand out closed models they don't own (AetherComputee); UnoRouter rejected for the same reason
- Guides: quickstart, choosing a provider, Claude Code with free models, coding tools, frameworks, failover & rate limits, privacy & commercial use, FAQ
- Runnable examples, including an automatic failover client and a LiteLLM config for Claude Code
- Data in `data/*.json`, generator (`scripts/build.py`), validator, endpoint checker and CI with a monthly link check
- Claude Code slash commands: `/find-free-model`, `/setup-provider`, `/compare`, `/verify-provider`, `/add-provider`
