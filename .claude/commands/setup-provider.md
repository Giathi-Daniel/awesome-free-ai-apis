---
description: Set up a free provider end to end (key, .env, first call, optional Claude Code)
argument-hint: <provider id or name, e.g. groq>
---

Help me set up the free provider: $ARGUMENTS

1. Find it in `data/providers.json` (match id or name) and read `providers/<id>.md`.
2. Tell me exactly where to get the key (`key_url`), what sign-up needs (card / phone), and the free limits.
3. Create or update a `.env.example` with the right variable name (`<ID>_API_KEY`), and make sure `.env` is in `.gitignore`.
4. Write `try_<id>.py` that calls the provider with the OpenAI SDK using its `base_url` and a free chat model ID from `data/models.json`, and run it if a key is present.
5. If the provider has an Anthropic endpoint (`anthropic_url` or `anthropic: true`), show the Claude Code environment variables too; otherwise point to `guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy`.
