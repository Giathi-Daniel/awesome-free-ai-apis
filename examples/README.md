<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**
<!-- /nav -->

# 🧪 Examples

Runnable, minimal, no frameworks. Each file says which free key it needs at the top.

| File | What it does | Needs |
|---|---|---|
| [`python/basic.py`](python/basic.py) | The smallest possible call | `GROQ_API_KEY` |
| [`python/streaming.py`](python/streaming.py) | Stream tokens as they arrive | `GEMINI_API_KEY` |
| [`python/failover.py`](python/failover.py) | **Automatic failover** across 6 free providers on 429 / 5xx / timeout | any keys you have (one provider needs none) |
| [`python/embeddings.py`](python/embeddings.py) | Free embeddings + tiny semantic search | nothing (OVH anonymous) or `OVH_API_KEY` |
| [`node/basic.mjs`](node/basic.mjs) | The smallest call in Node.js | `OPENROUTER_API_KEY` |
| [`curl.sh`](curl.sh) | Hit several providers from the terminal | any keys you have |
| [`claude-code/settings.free.json`](claude-code/settings.free.json) | Claude Code on a free Anthropic-compatible provider | a free Z.AI key |
| [`claude-code/litellm-config.yaml`](claude-code/litellm-config.yaml) | One local endpoint, four free providers, failover, works in Claude Code | any keys you have |

```bash
pip install openai
export GROQ_API_KEY=...                  # get one free: providers/groq.md
python examples/python/basic.py
```

> [!TIP]
> Put keys in a `.env` file and load them with `set -a; source .env; set +a`. `.env` is already in `.gitignore`: never commit keys.

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
