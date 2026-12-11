**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# VLM Run Gateway

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> 100 free credits on sign-up (~$1, at $0.01/credit); Duration: One-time, then pay-as-you-go

An OpenAI-compatible gateway for vision, OCR and language models. Calls work anonymously (no Authorization header, or "Bearer vlmrun") within per-IP limits. A free account adds 100 credits (about $1) and higher rate limits. Every call is still priced per token or image, with a $0.001 minimum.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | 100 free credits on sign-up (~$1, at $0.01/credit); Duration: One-time, then pay-as-you-go |
| Rate limit | Anonymous: 10/min, 30/hr per IP; with free key: 240/min, 10,000/hr |
| Daily / monthly limit | Anonymous: 100 requests/day per IP |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://gateway.vlm.run/v1/openai` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://docs.vlm.run/gateway/rate-limits](https://docs.vlm.run/gateway/rate-limits) |
| Get an API key | [https://docs.vlm.run/gateway/rate-limits](https://docs.vlm.run/gateway/rate-limits) |
| Last verified | 2026-12-10 |

## Free models (5)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Qwen3.8 27B | `qwen/qwen3.8-27b` | chat | 168K | — |
| Gemma 4 26B A4B IT | `google/gemma4-26b-a4b-it` | chat | 82K | — |
| Qwen3.5 0.8B | `qwen/qwen3.5-0.8b` | chat | 82K | — |
| DiffusionGemma 26B A4B | `google/diffusiongemma-26b-a4b-it` | chat | 82K | — |
| GLM OCR | `zai-org/glm-ocr` | ocr | 8K | — |

## Quick start

### curl

```bash
export VLM_RUN_GATEWAY_API_KEY="your-key"
curl https://gateway.vlm.run/v1/openai/chat/completions \
  -H "Authorization: Bearer $VLM_RUN_GATEWAY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen/qwen3.8-27b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://gateway.vlm.run/v1/openai", api_key=os.environ["VLM_RUN_GATEWAY_API_KEY"])
reply = client.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20VLM%20Run%20Gateway%20%28https%3A%2F%2Fdocs.vlm.run%2Fgateway%2Frate-limits%29.%20Base%20URL%3A%20https%3A%2F%2Fgateway.vlm.run%2Fv1%2Fopenai.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Anonymous%3A%2010%2Fmin%2C%2030%2Fhr%20per%20IP%3B%20with%20free%20key%3A%20240%2Fmin%2C%2010%2C000%2Fhr%3B%20Anonymous%3A%20100%20requests%2Fday%20per%20IP%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
