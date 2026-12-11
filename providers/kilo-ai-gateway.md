**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Kilo AI Gateway

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-11-D97757?style=flat-square)

> Default free models only

Universal OpenAI-compatible AI gateway from the Kilo Code team (380+ models; Kilo was acquired by Anaconda in 2026). Free models such as Nemotron 3.5 Lightning, Nemotron 3 Ultra, Cohere North Mini Code, Beam and kilo-auto/free can be used anonymously or with a key, limited to 200 requests per hour per IP. Base URL: https://ai-gateway.kilo.ai/api/v1. The free list rotates; paid options are pay-as-you-go and Kilo Pass.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | 200 requests/hour per IP on free models (anonymous use allowed) |
| Daily / monthly limit | Default free models only |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://ai-gateway.kilo.ai/api/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://kilo.ai/gateway](https://kilo.ai/gateway) |
| Get an API key | [https://kilo.ai/gateway](https://kilo.ai/gateway) |
| Last verified | 2026-12-10 |

## Free models (11)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Nemotron 3.5 Lightning | `nvidia/nemotron-3.5-lightning:free` | chat | 1M | — |
| Nemotron 3 Nano Omni Reasoning | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | chat | 256K | ✅ |
| Reflection Beam 1.0 | `reflection/beam-free` | chat | 1M | — |
| Nemotron 3.5 Super VL | `nvidia/nemotron-3.5-super-vl:free` | chat | 1M | ✅ |
| Nemotron 3 Ultra 550B A55B | `nvidia/nemotron-3-ultra-550b-a55b:free` | chat | 1M | — |
| Kilo Auto (Free) | `kilo-auto/free` | chat | 256K | — |
| Glyph Cluster (stealth) | `stealth/glyph-cluster` | chat | 256K | — |
| ERNIE 5.5 Flash Preview | `baidu/ernie-5.5-flash-preview:free` | chat | 1M | — |
| LFM3 1.7B | `liquid/lfm-3-1.7b:free` | chat | 262K | — |
| Particle-1 | `particle-ai/particle-1:free` | chat | 1.1M | — |
| Recursive Flint v1.0 | `recursive/flint-v1.0:free` | chat | 262K | — |

## Quick start

### curl

```bash
export KILO_AI_GATEWAY_API_KEY="your-key"
curl https://ai-gateway.kilo.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $KILO_AI_GATEWAY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "nvidia/nemotron-3.5-lightning:free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://ai-gateway.kilo.ai/api/v1", api_key=os.environ["KILO_AI_GATEWAY_API_KEY"])
reply = client.chat.completions.create(
    model="nvidia/nemotron-3.5-lightning:free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-28 | Models no longer free | Not available for free at Kilo AI Gateway any more. |
| 2026-11-23 | Models no longer free | No longer in Kilo Gateway's model list. |
| 2026-11-18 | Models no longer free | No longer listed (checked against Kilo AI Gateway's own model catalog). |
| 2026-11-18 | Free models added | — |
| 2026-11-04 | Models no longer free | No longer flagged free in the Kilo Gateway catalog (api.kilo.ai/api/gateway/models, Nov 4, 2026). |
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Models no longer free | Now paid on Kilo Gateway (live catalog, Oct 21 2026). |
| 2026-10-21 | Free models added | — |

## Verification notes

Gateway page 2026-12-10 confirms a free tier with "Access to default free models".

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Kilo%20AI%20Gateway%20%28https%3A%2F%2Fkilo.ai%2Fgateway%29.%20Base%20URL%3A%20https%3A%2F%2Fai-gateway.kilo.ai%2Fapi%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28200%20requests%2Fhour%20per%20IP%20on%20free%20models%20%28anonymous%20use%20allowed%29%3B%20Default%20free%20models%20only%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
