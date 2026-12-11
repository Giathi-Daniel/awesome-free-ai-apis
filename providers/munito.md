**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Munito AI 🆕

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> Free tier for new accounts with a verified phone number, when capacity is available

EU open-model inference provider (Y Combinator-backed) with zero data retention and OpenAI- and Anthropic-compatible APIs; EU and US regional hosts. Accounts with a verified phone fall back to the free tier whenever their balance is zero.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier for new accounts with a verified phone number, when capacity is available |
| Rate limit | Not published |
| Daily / monthly limit | Daily free allowance (amount not published on the pricing page) |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://api.munito.ai/inference/v1` |
| Native base URL | — |
| Anthropic-compatible URL | Yes (see provider docs) |
| Extra setup | None |
| Website | [https://docs.munito.ai/pricing](https://docs.munito.ai/pricing) |
| Get an API key | [https://console.munito.ai/](https://console.munito.ai/) |
| Last verified | 2026-12-10 |

## Free models (5)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| DeepSeek V4 Flash | `deepseek-ai/deepseek-v4-flash` | chat | 1M | — |
| DeepSeek V4.1 Flash 1017 | `deepseek-ai/deepseek-v4.1-flash-1017` | chat | 1M | — |
| GLM-5.3-Flash | `zai-org/glm-5.3-flash` | chat | 1M | — |
| Qwen3.8 27B | `qwen/qwen3.8-27b` | chat | 256K | — |
| Gemma 4 12B | `google/gemma-4-12b` | chat | 32K | — |

## Quick start

### curl

```bash
export MUNITO_API_KEY="your-key"
curl https://api.munito.ai/inference/v1/chat/completions \
  -H "Authorization: Bearer $MUNITO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-ai/deepseek-v4.1-flash-1017", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.munito.ai/inference/v1", api_key=os.environ["MUNITO_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-ai/deepseek-v4.1-flash-1017",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

This provider also documents an Anthropic-compatible (`/v1/messages`) endpoint: copy its URL from the provider's docs into `ANTHROPIC_BASE_URL`. Full walkthrough: [Claude Code with free models](../guides/claude-code-with-free-models.md).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-10 | New free provider | EU zero-retention provider; free tier for phone-verified accounts when capacity allows. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Munito%20AI%20%28https%3A%2F%2Fdocs.munito.ai%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.munito.ai%2Finference%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%3B%20Daily%20free%20allowance%20%28amount%20not%20published%20on%20the%20pricing%20page%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
