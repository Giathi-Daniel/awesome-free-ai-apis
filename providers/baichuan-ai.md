**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Baichuan AI

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> Trial credits for new accounts (terms not published)

> [!WARNING]
> - Free-trial terms are not published. Treat this as unconfirmed.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | Trial credits for new accounts (terms not published) |
| Rate limit | — |
| Daily / monthly limit | — |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.baichuan-ai.com/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://platform.baichuan-ai.com/](https://platform.baichuan-ai.com/) |
| Get an API key | [https://platform.baichuan-ai.com/](https://platform.baichuan-ai.com/) |
| Last verified | 2026-12-10 |

## Free models (6)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Baichuan-M3-Plus | `Baichuan-M3-Plus` | chat | 32K | — |
| Baichuan-M3 | `Baichuan-M3` | chat | 32K | — |
| Baichuan4-Turbo | `Baichuan4-Turbo` | chat | 32K | — |
| Baichuan4-Air | `Baichuan4-Air` | chat | 32K | — |
| Baichuan4 | `Baichuan4` | chat | 32K | — |
| Baichuan3-Turbo-128k | `Baichuan3-Turbo-128k` | chat | 128K | — |

## Quick start

### curl

```bash
export BAICHUAN_AI_API_KEY="your-key"
curl https://api.baichuan-ai.com/v1/chat/completions \
  -H "Authorization: Bearer $BAICHUAN_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "Baichuan-M3-Plus", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.baichuan-ai.com/v1", api_key=os.environ["BAICHUAN_AI_API_KEY"])
reply = client.chat.completions.create(
    model="Baichuan-M3-Plus",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-29 | New free provider | — |

## Verification notes

Not in the public directory tables; free-trial terms not published.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Baichuan%20AI%20%28https%3A%2F%2Fplatform.baichuan-ai.com%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.baichuan-ai.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28%3B%20%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
