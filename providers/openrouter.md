**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# OpenRouter

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-14-D97757?style=flat-square)

> 50 requests/day (up to 1000 with $10 topup)

OpenRouter is a single OpenAI-compatible API in front of hundreds of models. Models whose id ends in :free cost nothing: 20 requests/minute and 50 requests/day, or 1,000 requests/day once you have bought at least $10 of credits. The free list rotates often; some free models have an announced end date (Poolside Laguna S/XS 2.1 free: October 31, 2026).

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | 20 requests/minute |
| Daily / monthly limit | 50 requests/day (up to 1000 with $10 topup) |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://openrouter.ai/api/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | `https://openrouter.ai/api` |
| Extra setup | None |
| Website | [https://openrouter.ai/](https://openrouter.ai/) |
| Get an API key | [https://openrouter.ai/](https://openrouter.ai/) |
| Last verified | 2026-12-10 |

## Free models (14)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Gemma 4 31B IT | `google/gemma-4-31b-it:free` | chat | 262K | — |
| NVIDIA Nemotron 3 Ultra | `nvidia/nemotron-3-ultra-550b-a55b:free` | chat | 1M | — |
| Recursive Flint v1.0 (free) | `recursive/flint-v1.0:free` | chat | 262K | — |
| Nemotron 3.5 Super VL | `nvidia/nemotron-3.5-super-vl:free` | chat | 1M | ✅ |
| Nemotron 3 Nano Omni 30B A3B Reasoning | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | chat | 256K | ✅ |
| Gemma 4 26B A4B IT | `google/gemma-4-26b-a4b-it:free` | chat | 262K | — |
| Cohere North Mini Code | `cohere/north-mini-code:free` | chat | 256K | — |
| Dots3-Note Preview | `dots-studio/dots-3-note-preview:free` | chat | 512K | — |
| NVIDIA Nemotron 3.5 Lightning | `nvidia/nemotron-3.5-lightning:free` | chat | 1M | — |
| ERNIE 5.5 Flash Preview | `baidu/ernie-5.5-flash-preview:free` | chat | 1M | — |
| Ling 3.2 Flash | `inclusionai/ling-3.2-flash:free` | chat | 1.1M | — |
| LFM3 1.7B | `liquid/lfm-3-1.7b:free` | chat | 262K | — |
| Particle-1 | `particle-ai/particle-1:free` | chat | 1.1M | — |
| Inkling 2 Small | `thinkingmachines/inkling-2-small:free` | video | 1.1M | — |

## Quick start

### curl

```bash
export OPENROUTER_API_KEY="your-key"
curl https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "google/gemma-4-31b-it:free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
reply = client.chat.completions.create(
    model="google/gemma-4-31b-it:free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code (native Anthropic endpoint)

```bash
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="$OPENROUTER_API_KEY"
export ANTHROPIC_MODEL="google/gemma-4-31b-it:free"
export ANTHROPIC_SMALL_FAST_MODEL="google/gemma-4-31b-it:free"
claude
```

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-18 | Models no longer free | No longer in the free list (checked against OpenRouter's own model catalog). |
| 2026-11-18 | Free models added | — |
| 2026-11-04 | Models no longer free | The free :free variant is no longer in OpenRouter's public model list; only the paid version remains. Source: https://openrouter.ai/api/v1/models (checked… |
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Models no longer free | — |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Models no longer free | The :free variant was removed from OpenRouter (live /api/v1/models, Oct 13 2026). |
| 2026-10-13 | Free models added | — |

## Verification notes

Confirmed 2026-12-10 on the official limits page: ":free" models are limited to 20 requests/min and 50 requests/day (1,000/day once at least $10 credit has ever been bought).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20OpenRouter%20%28https%3A%2F%2Fopenrouter.ai%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fopenrouter.ai%2Fapi%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2820%20requests%2Fminute%3B%2050%20requests%2Fday%20%28up%20to%201000%20with%20%2410%20topup%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
