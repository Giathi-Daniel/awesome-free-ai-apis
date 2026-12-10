---
description: Find the best free model and provider for a task
argument-hint: <what you want to do, e.g. "long-context coding agent, no card">
---

Find the best free AI model for: $ARGUMENTS

1. Read `data/providers.json` and `data/models.json` (and `guides/choosing-a-provider.md` for context).
2. Filter to providers and models that fit the request: model type, context length, vision, speed, region, and whether the user can add a card or verify a phone (ask one short question if that is unclear and it matters).
3. Recommend **3 options in failover order**. For each give: provider, exact model ID, base URL, the free limits, sign-up friction, and a link to its `providers/<id>.md` page.
4. Finish with a ready-to-run Python snippet (OpenAI SDK) for the first option, reading the key from an environment variable.

Only use what is in `data/`. If the data marks something with a flag (limited-time, models-unconfirmed, logs-prompts), say so.
