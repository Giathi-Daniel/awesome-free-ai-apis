**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Logfare 🆕

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> Free standard-tier models with fair-use limits

Free OpenAI- and Anthropic-compatible gateway run by Solexsis Research LLC. Use logfare/auto to be routed to whichever model is up. PRIVACY: every request (prompts and completions) is logged and, after PII scrubbing, may be used in internal evaluation datasets; opt out at logfare.ai/consent. Premium models need a training opt-in.

> [!WARNING]
> - Every request is logged and may be used for research or evaluation. Never send private data.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free standard-tier models with fair-use limits |
| Rate limit | Fair-use limits (figures not published) |
| Daily / monthly limit | Not published |
| Sign-up | Username + password only (no email, no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://logfare.ai/v1` |
| Native base URL | — |
| Anthropic-compatible URL | `https://logfare.ai` |
| Extra setup | None |
| Website | [https://logfare.ai](https://logfare.ai) |
| Get an API key | [https://logfare.ai/register](https://logfare.ai/register) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Logfare Auto (router) | `logfare/auto` | chat | — | ✅ |
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash` | chat | 1M | ✅ |
| DeepSeek V4.1 Flash 1017 | `deepseek-v4.1-flash-1017` | chat | 1M | ✅ |

## Quick start

### curl

```bash
export LOGFARE_API_KEY="your-key"
curl https://logfare.ai/v1/chat/completions \
  -H "Authorization: Bearer $LOGFARE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-v4.1-flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://logfare.ai/v1", api_key=os.environ["LOGFARE_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4.1-flash",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code (native Anthropic endpoint)

```bash
export ANTHROPIC_BASE_URL="https://logfare.ai"
export ANTHROPIC_AUTH_TOKEN="$LOGFARE_API_KEY"
export ANTHROPIC_MODEL="deepseek-v4.1-flash"
export ANTHROPIC_SMALL_FAST_MODEL="deepseek-v4.1-flash"
claude
```

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-10 | New free provider | Free standard-tier models with fair-use limits; every request is logged. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Logfare%20%28https%3A%2F%2Flogfare.ai%29.%20Base%20URL%3A%20https%3A%2F%2Flogfare.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Fair-use%20limits%20%28figures%20not%20published%29%3B%20Not%20published%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
