**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Wallaby 🆕

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-2-D97757?style=flat-square)

> $0.50 free trial credit, no card

Australian OpenAI- and Anthropic-compatible gateway for Kimi K3.1 Pro (standard and Highspeed) and Kimi K3, about 10% below list price, with no content logging. New accounts get $0.50 of trial credit.

> [!WARNING]
> - The base URL comes from the provider's integration docs. Confirm it in your dashboard if a call fails.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | $0.50 free trial credit, no card |
| Rate limit | Not published |
| Daily / monthly limit | Credit-based |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.wallabytoken.com/v1` |
| Native base URL | — |
| Anthropic-compatible URL | Yes (see provider docs) |
| Extra setup | None |
| Website | [https://wallabytoken.com/pricing](https://wallabytoken.com/pricing) |
| Get an API key | [https://api.wallabytoken.com/register](https://api.wallabytoken.com/register) |
| Last verified | 2026-12-10 |

## Free models (2)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Kimi K3.1 Pro | `kimi-k3.1-pro` | chat | — | ✅ |
| Kimi K3 | `kimi-k3` | chat | — | — |

## Quick start

### curl

```bash
export WALLABY_API_KEY="your-key"
curl https://api.wallabytoken.com/v1/chat/completions \
  -H "Authorization: Bearer $WALLABY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "kimi-k3.1-pro", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.wallabytoken.com/v1", api_key=os.environ["WALLABY_API_KEY"])
reply = client.chat.completions.create(
    model="kimi-k3.1-pro",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

This provider also documents an Anthropic-compatible (`/v1/messages`) endpoint: copy its URL from the provider's docs into `ANTHROPIC_BASE_URL`. Full walkthrough: [Claude Code with free models](../guides/claude-code-with-free-models.md).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-10 | New free provider | $0.50 free trial credit for Kimi K3.1 Pro and Kimi K3, no card. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Wallaby%20%28https%3A%2F%2Fwallabytoken.com%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.wallabytoken.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%3B%20Credit-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
