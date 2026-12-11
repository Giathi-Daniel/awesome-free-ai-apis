**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Requesty

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-8-D97757?style=flat-square)

> 200 requests/day (new orgs) / 1,000/day (paying orgs), shared across free models

AI gateway and router with a built-in free tier. Route requests across multiple providers with automatic fallback, caching, and load balancing. Free tier: 200 requests/day on free models, no credit card required.

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | 20 RPM on free models (60 RPM for paying orgs) |
| Daily / monthly limit | 200 requests/day (new orgs) / 1,000/day (paying orgs), shared across free models |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://router.requesty.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://requesty.ai/](https://requesty.ai/) |
| Get an API key | [https://requesty.ai/](https://requesty.ai/) |
| Last verified | 2026-12-10 |

## Free models (8)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Gemma 4 31B IT | `google/gemma-4-31b-it` | chat | 262K | — |
| Nemotron 3 Nano Omni Reasoning | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | chat | 131K | ✅ |
| Nemotron 3 Nano 30B A3B | `nvidia/nemotron-3-nano-30b-a3b` | chat | 262K | — |
| Mistral Leanstral 1.5 | `mistral/leanstral-1-5` | chat | 262K | — |
| Meta Muse Glimmer 30B | `nvidia/muse-glimmer-30b` | chat | 131K | — |
| inclusionAI Ling 3.1 Flash | `novita/ling-3.1-flash` | chat | 262K | — |
| Nemotron 3.5 Lightning 30B A3B | `nvidia/nemotron-3.5-lightning-30b-a3b` | chat | 1M | — |
| NVIDIA Nemotron 3 Ultra | `nvidia/nemotron-3-ultra-550b-a55b` | chat | 1M | — |

## Quick start

### curl

```bash
export REQUESTY_API_KEY="your-key"
curl https://router.requesty.ai/v1/chat/completions \
  -H "Authorization: Bearer $REQUESTY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "google/gemma-4-31b-it", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://router.requesty.ai/v1", api_key=os.environ["REQUESTY_API_KEY"])
reply = client.chat.completions.create(
    model="google/gemma-4-31b-it",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-18 | Models no longer free | No longer in the catalog (checked against Requesty's own model catalog). |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Free models added | — |
| 2026-10-04 | Models no longer free | Paid model on Requesty, not part of the free models list (Oct 2026 check). |
| 2026-10-04 | Free models added | — |

## Verification notes

Model-list check: Public model list: 4 of 8 listed models not found (novita/ling-3.1-flash, nvidia/muse-glimmer-30b, mistral/leanstral-1-5).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Requesty%20%28https%3A%2F%2Frequesty.ai%2F%29.%20Base%20URL%3A%20https%3A%2F%2Frouter.requesty.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2820%20RPM%20on%20free%20models%20%2860%20RPM%20for%20paying%20orgs%29%3B%20200%20requests%2Fday%20%28new%20orgs%29%20%2F%201%2C000%2Fday%20%28paying%20orgs%29%2C%20shared%20across%20free%20models%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
