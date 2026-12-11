**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Zro (MoonMath)

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-1-D97757?style=flat-square)

> Resets every day (Flash models only)

Zro is a coding-focused inference service from MoonMath. The Free plan includes a daily allowance on GLM-5.3 Flash and DeepSeek V4.1 Flash that resets every day, through an OpenAI-compatible API with zero request retention and no training on requests. A CLI (`zro launch claude`) sets up Claude Code and other agents automatically. Paid plans start at $20/month or $5 usage packs.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | Daily usage allowance (amount not published) |
| Daily / monthly limit | Resets every day (Flash models only) |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://zro.moonmath.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://zro.moonmath.ai](https://zro.moonmath.ai) |
| Get an API key | [https://zro.moonmath.ai](https://zro.moonmath.ai) |
| Last verified | 2026-12-10 |

## Free models (1)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash` | chat | 1M | — |

## Quick start

### curl

```bash
export ZRO_API_KEY="your-key"
curl https://zro.moonmath.ai/v1/chat/completions \
  -H "Authorization: Bearer $ZRO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-v4.1-flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://zro.moonmath.ai/v1", api_key=os.environ["ZRO_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4.1-flash",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-28 | Models no longer free | Not offered for free by Zro (MoonMath) any more. |
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Zro%20%28MoonMath%29%20%28https%3A%2F%2Fzro.moonmath.ai%29.%20Base%20URL%3A%20https%3A%2F%2Fzro.moonmath.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Daily%20usage%20allowance%20%28amount%20not%20published%29%3B%20Resets%20every%20day%20%28Flash%20models%20only%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
