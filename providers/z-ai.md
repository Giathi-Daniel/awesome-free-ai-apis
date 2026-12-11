**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Z.AI (GLM)

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> ~1,000 requests/day (Flash tier)

Zhipu AI's global platform for the GLM model family. GLM-4.5-Flash and GLM-4.7-Flash are free, rate-limited models with strong coding performance, served through an OpenAI-compatible endpoint. Note: GLM-5.3-Flash is now paid on Z.AI directly ($0.15 in / $0.50 out per 1M tokens), even though some gateways still serve it free.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | ~1 request/second (Flash models) |
| Daily / monthly limit | ~1,000 requests/day (Flash tier) |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.z.ai/api/paas/v4` |
| Native base URL | Same as above |
| Anthropic-compatible URL | `https://api.z.ai/api/anthropic` |
| Extra setup | None |
| Website | [https://z.ai/](https://z.ai/) |
| Get an API key | [https://z.ai/](https://z.ai/) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GLM-4.6V-Flash (vision) | `glm-4.6v-flash` | chat | — | ✅ |
| GLM-4.5-Flash | `glm-4.5-flash` | chat | 128K | — |
| GLM-4.7-Flash | `glm-4.7-flash` | chat | 128K | — |

## Quick start

### curl

```bash
export Z_AI_API_KEY="your-key"
curl https://api.z.ai/api/paas/v4/chat/completions \
  -H "Authorization: Bearer $Z_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "glm-4.7-flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.z.ai/api/paas/v4", api_key=os.environ["Z_AI_API_KEY"])
reply = client.chat.completions.create(
    model="glm-4.7-flash",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code (native Anthropic endpoint)

```bash
export ANTHROPIC_BASE_URL="https://api.z.ai/api/anthropic"
export ANTHROPIC_AUTH_TOKEN="$Z_AI_API_KEY"
export ANTHROPIC_MODEL="glm-4.7-flash"
export ANTHROPIC_SMALL_FAST_MODEL="glm-4.7-flash"
claude
```

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-10 | Models no longer free | GLM-5.3-Flash is now paid on Z.AI directly ($0.15 in / $0.50 out per 1M tokens); GLM-4.7-Flash, GLM-4.5-Flash and GLM-4.6V-Flash stay free. |
| 2026-10-04 | Free models added | — |

## Verification notes

Pricing page 2026-12-10: GLM-4.7-Flash, GLM-4.5-Flash and GLM-4.6V-Flash are priced Free. OUTDATED/CAUTION: GLM-5.3-Flash is now paid at Z.AI directly ($0.15 in / $0.50 out per 1M tokens) even though other gateways list it free.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Z.AI%20%28GLM%29%20%28https%3A%2F%2Fz.ai%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.z.ai%2Fapi%2Fpaas%2Fv4.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28~1%20request%2Fsecond%20%28Flash%20models%29%3B%20~1%2C000%20requests%2Fday%20%28Flash%20tier%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
