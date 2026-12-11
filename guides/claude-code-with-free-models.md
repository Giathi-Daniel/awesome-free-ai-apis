<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**
<!-- /nav -->

# 🤖 Claude Code with free models

[Claude Code](https://code.claude.com/docs/en/overview) talks to the **Anthropic Messages API** (`/v1/messages`), not the OpenAI Chat Completions API. That gives you three ways to run it on free models:

| Option | Works with | Effort |
|---|---|---|
| **[A. Native Anthropic endpoint](#option-a-providers-with-a-native-anthropic-endpoint)** | Providers that speak `/v1/messages` themselves | ⭐ 3 environment variables |
| **[B. Proxy](#option-b-any-openai-compatible-provider-through-a-proxy)** | Any of the OpenAI-compatible providers in this repo | ⭐⭐ one small local proxy |
| **[C. Fully local](#option-c-fully-local-and-offline)** | Ollama / LM Studio on your machine | ⭐⭐ a decent GPU or Apple Silicon |

> [!IMPORTANT]
> Free open models are **not Claude**. They are good for routine edits, tests, docs and scripts, but expect weaker multi-step reasoning on hard tasks. Agent sessions send **many requests in a row**, so pick providers with at least ~30 requests/minute, or use a failover proxy.

---

## Option A: providers with a native Anthropic endpoint

Set three variables and launch:

```bash
export ANTHROPIC_BASE_URL="https://api.z.ai/api/anthropic"
export ANTHROPIC_AUTH_TOKEN="your-z-ai-key"
export ANTHROPIC_MODEL="glm-4.7-flash"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="glm-4.5-flash"   # the "small/fast" model Claude Code uses for background tasks
claude
```

| Provider | `ANTHROPIC_BASE_URL` | Good free `ANTHROPIC_MODEL` | Notes |
|---|---|---|---|
| [Z.AI](../providers/z-ai.md) | `https://api.z.ai/api/anthropic` | `glm-4.7-flash` | ~1 request/second, ~1,000/day on Flash models. Email sign-up. |
| [FreeInference](../providers/freeinference.md) | `https://freeinference.org/anthropic` | `deepseek-v4-flash` | Harvard SEAS research service. Requests may be logged for research. |
| [OpenRouter](../providers/openrouter.md) | `https://openrouter.ai/api` | any `:free` model, e.g. `google/gemma-4-31b-it:free` | 50 requests/day free (1,000/day after a one-time $10 top-up). |
| [Logfare](../providers/logfare.md) | `https://logfare.ai` | `logfare/auto` | Logs every request. Never use it on private code. |
| [AIHubMix](../providers/aihubmix.md) · [Gonka Broker](../providers/gonka-broker.md) · [Moark](../providers/moark.md) · [Token Harbor](../providers/token-harbor.md) · [Munito](../providers/munito.md) · [Wallaby](../providers/wallaby.md) | see each provider's docs | see provider page | These document an Anthropic-format endpoint too. |

Full, always-current list: **[Anthropic-compatible providers](../providers/anthropic-compatible.md)**.

### Make it permanent

Put the same values in `~/.claude/settings.json` (all projects) or `.claude/settings.json` (one project):

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.z.ai/api/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "your-z-ai-key",
    "ANTHROPIC_MODEL": "glm-4.7-flash",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "glm-4.5-flash"
  }
}
```

A ready file is in [`examples/claude-code/settings.free.json`](../examples/claude-code/settings.free.json). Don't commit a settings file that contains a key: put it in `.claude/settings.local.json`, which is git-ignored.

---

## Option B: any OpenAI-compatible provider through a proxy

Run a small proxy on your machine that accepts Anthropic requests and forwards them to an OpenAI-compatible provider. Two popular choices:

### LiteLLM proxy (also gives you failover)

```bash
pip install 'litellm[proxy]'
export GROQ_API_KEY=... CEREBRAS_API_KEY=... OPENROUTER_API_KEY=...
litellm --config examples/claude-code/litellm-config.yaml --port 4000
```

Then point Claude Code at it:

```bash
export ANTHROPIC_BASE_URL="http://localhost:4000"
export ANTHROPIC_AUTH_TOKEN="sk-local-anything"
export ANTHROPIC_MODEL="free-coder"        # the model_name from the config
claude
```

The [config in this repo](../examples/claude-code/litellm-config.yaml) defines one `free-coder` model backed by **three free providers**. When one returns HTTP 429, LiteLLM moves on to the next.

### claude-code-router

[claude-code-router](https://github.com/musistudio/claude-code-router) is a community proxy built for exactly this. Install it, add providers (base URL + key + models) to its config, and start Claude Code through it (`ccr code`). It can also route background, long-context and "thinking" requests to different free models.

---

## Option C: fully local and offline

No limits, no account, nothing leaves your machine. Ollama and LM Studio both serve an Anthropic-compatible endpoint:

```bash
ollama pull gpt-oss:20b          # ~13 GB; or qwen3.8:27b / gemma4:12b depending on your memory
export ANTHROPIC_BASE_URL="http://localhost:11434"
export ANTHROPIC_AUTH_TOKEN="ollama"
export ANTHROPIC_MODEL="gpt-oss:20b"
claude
```

LM Studio: start the server in the app (Developer tab), then use `http://localhost:1234` as the base URL. More tools and hardware tips: [Local & self-hosted](../local/README.md).

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| `404` or `model not found` | Wrong `ANTHROPIC_MODEL`. Use the exact ID from the provider page, including prefixes like `google/` or suffixes like `:free`. |
| `429 Too Many Requests` mid-task | Free tier exhausted. Use Option B with 2-3 providers, or wait for the window to reset. |
| Tool calls fail or loop | Some small models handle tools poorly. Use a larger model (GLM-4.7-Flash, GPT-OSS 120B, Qwen3.8 27B, DeepSeek V4 Flash). |
| Background tasks hit a paid model | Also set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to a free model. |
| Context errors on big repos | Pick a long-context model (Gemini Flash, Nemotron 3.5 Lightning, DeepSeek V4 Flash with 1M) or use `/compact` more often. |

## Also see

- [Coding tools setup](../tools/coding-tools.md): Cursor, Codex CLI, OpenCode
- [Failover & rate limits](failover-and-rate-limits.md)
- Claude Code skills, agents, MCP servers and hooks: **[quants.md](https://quants.md)**

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
