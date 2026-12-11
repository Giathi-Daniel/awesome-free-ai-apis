**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# BazaarLink

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-4-D97757?style=flat-square)

> 60 weighted units/day (120 with credit), resets 00:00 UTC

BazaarLink is a Taiwanese OpenAI-compatible AI gateway (operated by 集聯科技有限公司) with 120+ models and a daily free tier that needs no credit card: 10 requests/minute and 60 weighted request units per day (20 RPM / 120 units once you hold any credit), 2 concurrent free requests per account, reset at 00:00 UTC. Free models rotate; at the time of writing they include Qwen3.7 Flash, Reflection Beam, Nemotron 3.5 Lightning, Glyph Cluster and DeepSeek V4 Flash. Small, young provider: verify before relying on it.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | 10 RPM (20 RPM with any credit), 2 concurrent requests |
| Daily / monthly limit | 60 weighted units/day (120 with credit), resets 00:00 UTC |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.bazaarlink.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://bazaarlink.ai/free](https://bazaarlink.ai/free) |
| Get an API key | [https://bazaarlink.ai/free](https://bazaarlink.ai/free) |
| Last verified | 2026-12-10 |

## Free models (4)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Qwen3.7 Flash | `qwen/qwen3.7-flash:free` | chat | — | — |
| Nemotron 3.5 Lightning (free) | `nvidia/nemotron-3.5-lightning-free:free` | chat | — | — |
| DeepSeek V4 Flash 0731 (free) | `deepseek/deepseek-v4-flash-0731free:free` | chat | — | — |
| Glyph Cluster (stealth) | `stealth/glyph-cluster:free` | chat | — | — |

## Quick start

### curl

```bash
export BAZAARLINK_API_KEY="your-key"
curl https://api.bazaarlink.ai/v1/chat/completions \
  -H "Authorization: Bearer $BAZAARLINK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen/qwen3.7-flash:free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.bazaarlink.ai/v1", api_key=os.environ["BAZAARLINK_API_KEY"])
reply = client.chat.completions.create(
    model="qwen/qwen3.7-flash:free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-18 | Models no longer free | No longer listed (checked against BazaarLink's own model catalog). |
| 2026-10-21 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20BazaarLink%20%28https%3A%2F%2Fbazaarlink.ai%2Ffree%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.bazaarlink.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2810%20RPM%20%2820%20RPM%20with%20any%20credit%29%2C%202%20concurrent%20requests%3B%2060%20weighted%20units%2Fday%20%28120%20with%20credit%29%2C%20resets%2000%3A00%20UTC%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
