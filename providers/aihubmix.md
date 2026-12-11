**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# AIHubMix (free models)

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-8-D97757?style=flat-square)

> 100 requests/day and 1M tokens/day per account (500 RPD on some, e.g. glm-4.7-flash-free, coding-minimax-m3-free)

An OpenAI-compatible model gateway that lists about 35 zero-priced "-free" routes next to its paid catalog. Each free route's description sets per-account limits, usually 5 RPM, 100 requests/day and 1M tokens/day. AIHubMix also has an Anthropic-format endpoint for coding clients.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | 5 RPM per account on most *-free routes |
| Daily / monthly limit | 100 requests/day and 1M tokens/day per account (500 RPD on some, e.g. glm-4.7-flash-free, coding-minimax-m3-free) |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://aihubmix.com/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | Yes (see provider docs) |
| Extra setup | None |
| Website | [https://aihubmix.com](https://aihubmix.com) |
| Get an API key | [https://aihubmix.com](https://aihubmix.com) |
| Last verified | 2026-12-10 |

## Free models (8)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Coding GLM 5.3 (free) | `coding-glm-5.3-free` | chat | 1M | — |
| Coding GLM 5.3 Flash (free) | `coding-glm-5.3-flash-free` | chat | 1M | — |
| Coding Kimi K3 (free) | `coding-kimi-k3-free` | chat | 1M | — |
| Coding MiniMax M3 (free) | `coding-minimax-m3-free` | chat | 1M | — |
| Xiaomi MiMo V2.6 Pro (free) | `xiaomi-mimo-v2.6-pro-free` | chat | 1M | — |
| Nemotron 3 Ultra 550B A55B (free) | `nemotron-3-ultra-550b-a55b-free` | chat | 1M | — |
| Gemma 4 31B IT (free) | `gemma-4-31b-it-free` | chat | 262K | — |
| GLM 4.7 Flash (free) | `glm-4.7-flash-free` | chat | 200K | — |

## Quick start

### curl

```bash
export AIHUBMIX_API_KEY="your-key"
curl https://aihubmix.com/v1/chat/completions \
  -H "Authorization: Bearer $AIHUBMIX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "glm-4.7-flash-free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://aihubmix.com/v1", api_key=os.environ["AIHUBMIX_API_KEY"])
reply = client.chat.completions.create(
    model="glm-4.7-flash-free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

This provider also documents an Anthropic-compatible (`/v1/messages`) endpoint: copy its URL from the provider's docs into `ANTHROPIC_BASE_URL`. Full walkthrough: [Claude Code with free models](../guides/claude-code-with-free-models.md).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20AIHubMix%20%28free%20models%29%20%28https%3A%2F%2Faihubmix.com%29.%20Base%20URL%3A%20https%3A%2F%2Faihubmix.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%285%20RPM%20per%20account%20on%20most%20%2A-free%20routes%3B%20100%20requests%2Fday%20and%201M%20tokens%2Fday%20per%20account%20%28500%20RPD%20on%20some%2C%20e.g.%20glm-4.7-flash-free%2C%20coding-minimax-m3-free%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
