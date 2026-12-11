<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**
<!-- /nav -->

# 🔁 Failover & rate limits

Every free tier has limits. The trick is not to find an unlimited one (there isn't one) but to **stack several** and move to the next when one says no.

## What the limits mean

| Term | Meaning | Typical free value |
|---|---|---|
| **RPM** | Requests per minute | 5-60 |
| **RPD** | Requests per day | 50-14,400 |
| **TPM / TPD** | Tokens per minute / day | 8K TPM, 200K-1M TPD |
| **Concurrency** | Requests in flight at once | 1-5 |
| **Neurons / credits** | Provider-specific units (Cloudflare neurons, ModelScope Magicubes…) | varies |

When you go over, you get **HTTP 429 Too Many Requests**, often with a `Retry-After` header telling you how many seconds to wait.

## Rule 1: back off politely

Retry the **same** provider only for short, per-minute limits, with exponential backoff and `Retry-After`:

```python
import time, random

def with_backoff(call, tries=4):
    for i in range(tries):
        try:
            return call()
        except Exception as e:                      # openai.RateLimitError in the SDK
            status = getattr(e, "status_code", None)
            if status != 429 or i == tries - 1:
                raise
            retry_after = float(getattr(getattr(e, "response", None), "headers", {}).get("retry-after", 0) or 0)
            time.sleep(retry_after or (2 ** i + random.random()))
```

## Rule 2: fail over to another provider

For daily caps, waiting is pointless: switch. The same model is often free on many hosts (see [models on many providers](../models/multi-provider.md)). For example, **GPT-OSS 120B** is free on Groq, Cloudflare Workers AI, OVH, Inferbase, Runcrate, NLP Cloud and more (plus trials at Cerebras, Fireworks and Scaleway).

A complete, dependency-light client that does this is in **[`examples/python/failover.py`](../examples/python/failover.py)**:

```bash
export GROQ_API_KEY=... GEMINI_API_KEY=... OPENROUTER_API_KEY=...
python examples/python/failover.py "Write a haiku about rate limits"
```

It tries each provider in order, skips any without a key, moves on after 429/5xx/timeouts, and remembers which provider is cooling down.

## Rule 3: let a router do it

[LiteLLM](https://docs.litellm.ai) can put several free providers behind one OpenAI- **and** Anthropic-compatible endpoint, with retries, cooldowns and fallbacks:

```yaml
# examples/claude-code/litellm-config.yaml (excerpt)
model_list:
  - model_name: free-coder
    litellm_params: { model: groq/openai/gpt-oss-120b, api_key: os.environ/GROQ_API_KEY }
  - model_name: free-coder
    litellm_params: { model: openrouter/google/gemma-4-31b-it:free, api_key: os.environ/OPENROUTER_API_KEY }
router_settings:
  routing_strategy: simple-shuffle
  num_retries: 2
  allowed_fails: 1
  cooldown_time: 60
```

Gateways like [OpenRouter](../providers/openrouter.md), [Requesty](../providers/requesty.md) and [Kilo](../providers/kilo-ai-gateway.md) also offer built-in fallback between models.

## Rule 4: spend fewer requests

- **Cache** identical prompts (even a dict or SQLite cache saves a lot during development).
- **Batch**: ask for 10 items in one request instead of 10 requests.
- **Use the small model for small jobs**: classification and extraction don't need a 120B model.
- **Stream** and stop early when you have what you need.
- **Trim context**: tokens-per-minute limits are usually hit before requests-per-minute.

## Please don't abuse free tiers

Creating many accounts or rotating keys to dodge limits breaks most providers' terms, and it's how free tiers die (see the [graveyard](../changelog/graveyard.md)). Stack **different** providers, not fake accounts.

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
