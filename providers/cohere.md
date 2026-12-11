**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Cohere

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-10-D97757?style=flat-square)

> 1,000 API calls/month (trial key)

Models share a common monthly quota.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | 20 requests/minute |
| Daily / monthly limit | 1,000 API calls/month (trial key) |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.cohere.ai/compatibility/v1` |
| Native base URL | `https://api.cohere.ai/v1` |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://cohere.com/](https://cohere.com/) |
| Get an API key | [https://cohere.com/](https://cohere.com/) |
| Last verified | 2026-12-10 |

## Free models (10)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Command A (111B) | `command-a-03-2025` | chat | 256K | — |
| Command A Translate | `command-a-translate-08-2025` | chat | 8K | — |
| Command A Vision | `command-a-vision-07-2025` | chat | 128K | ✅ |
| North Mini Code | `north-mini-code-1.0` | chat | 256K | — |
| Command A Reasoning | `command-a-reasoning-08-2025` | chat | 256K | — |
| Command R+ (08-2024) | `command-r-plus-08-2024` | chat | 128K | — |
| Command R (08-2024) | `command-r-08-2024` | chat | 128K | — |
| Command R7B (12-2024) | `command-r7b-12-2024` | chat | 128K | — |
| Command A+ | `command-a-plus-05-2026` | chat | 128K | — |
| Aya Expanse 32B | `c4ai-aya-expanse-32b` | chat | 128K | — |

## Quick start

### curl

```bash
export COHERE_API_KEY="your-key"
curl https://api.cohere.ai/compatibility/v1/chat/completions \
  -H "Authorization: Bearer $COHERE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "command-a-03-2025", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.cohere.ai/compatibility/v1", api_key=os.environ["COHERE_API_KEY"])
reply = client.chat.completions.create(
    model="command-a-03-2025",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | Free models added | — |
| 2026-10-04 | Free models added | — |

## Verification notes

Confirmed 2026-12-10: trial keys are free, 20 requests/min, 1,000 API calls/month. Docs now also list a newer "Command A+" model that is not in this model list.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Cohere%20%28https%3A%2F%2Fcohere.com%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.cohere.ai%2Fcompatibility%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2820%20requests%2Fminute%3B%201%2C000%20API%20calls%2Fmonth%20%28trial%20key%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
