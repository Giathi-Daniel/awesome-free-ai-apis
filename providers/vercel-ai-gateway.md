**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Vercel AI Gateway

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-10-D97757?style=flat-square)

> $5/month; Duration: Monthly (stops once you buy AI Gateway credits)

Unified OpenAI-compatible API for hundreds of models with no token markup. Every Vercel team gets $5 of free credit per month, usable on Free Tier eligible models with lower per-model rate limits; a few models (Nemotron 3.5 Lightning free, Beam free) are priced $0. Buying AI Gateway credits moves the team to the paid tier and the monthly free credit stops.

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | $5/month; Duration: Monthly (stops once you buy AI Gateway credits) |
| Rate limit | Lower per-model limits than the paid tier (429 on excess) |
| Daily / monthly limit | $5 monthly credit; Free Tier eligible models only |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://ai-gateway.vercel.sh/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://vercel.com/ai-gateway](https://vercel.com/ai-gateway) |
| Get an API key | [https://vercel.com/ai-gateway](https://vercel.com/ai-gateway) |
| Last verified | 2026-12-10 |

## Free models (10)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Nemotron 3.5 Lightning (free) | `nvidia/nemotron-3.5-lightning-free` | chat | 1M | — |
| Llama 3.3 70B | `meta/llama-3.3-70b` | chat | 128K | — |
| MiniMax M3.1 Flash | `minimax/minimax-m3.1-flash` | chat | 1M | — |
| GLM-4.7 Flash | `zai/glm-4.7-flash` | chat | 200K | — |
| Gemini 2.5 Flash | `google/gemini-2.5-flash` | chat | 1M | ✅ |
| GPT-OSS 120B | `openai/gpt-oss-120b` | chat | 128K | — |
| Beam 1.0 (free) | `reflection/beam-free` | chat | 1M | — |
| Ampersand v0.1 | `humansand/ampersand-v0.1` | chat | 1M | — |
| Recursive Flint v1.0 | `recursive/flint-v1.0` | chat | 262K | — |
| Glyph Cluster | `stealth/glyph-cluster` | chat | 256K | — |

## Quick start

### curl

```bash
export VERCEL_AI_GATEWAY_API_KEY="your-key"
curl https://ai-gateway.vercel.sh/v1/chat/completions \
  -H "Authorization: Bearer $VERCEL_AI_GATEWAY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-oss-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://ai-gateway.vercel.sh/v1", api_key=os.environ["VERCEL_AI_GATEWAY_API_KEY"])
reply = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-18 | Free models added | — |
| 2026-11-04 | Free models added | — |
| 2026-10-04 | New free provider | — |

## Verification notes

Model-list check: Public model list: 2 of 10 listed models not found (reflection/beam-free, recursive/flint-v1.0).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Vercel%20AI%20Gateway%20%28https%3A%2F%2Fvercel.com%2Fai-gateway%29.%20Base%20URL%3A%20https%3A%2F%2Fai-gateway.vercel.sh%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Lower%20per-model%20limits%20than%20the%20paid%20tier%20%28429%20on%20excess%29%3B%20%245%20monthly%20credit%3B%20Free%20Tier%20eligible%20models%20only%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
