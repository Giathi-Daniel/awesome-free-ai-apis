**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Fireworks AI

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-7-D97757?style=flat-square)

> Free starter credit for new accounts (amount no longer stated by Fireworks; historically $1); Duration: One-time

The fastest production platform for Generative AI. Run open-source models with blazing speed and efficiency. Specialized in fire-function calling and JSON mode.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | Free starter credit for new accounts (amount no longer stated by Fireworks; historically $1); Duration: One-time |
| Rate limit | 10 RPM (no payment method) / up to 6,000 RPM (with card + credits) |
| Daily / monthly limit | Credit-based |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.fireworks.ai/inference/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://fireworks.ai/](https://fireworks.ai/) |
| Get an API key | [https://fireworks.ai/](https://fireworks.ai/) |
| Last verified | 2026-12-10 |

## Free models (7)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Nemotron 3.5 Lightning 30B A3B | `accounts/fireworks/models/nemotron-lightning-3p5-30b-a3b` | chat | — | — |
| MiniMax M3 | `accounts/fireworks/models/minimax-m3` | chat | — | — |
| GPT-OSS 120B | `accounts/fireworks/models/gpt-oss-120b` | chat | — | — |
| GLM 5.3 Flash | `accounts/fireworks/models/glm-5p3-flash` | chat | — | — |
| GLM 5.3 | `accounts/fireworks/models/glm-5p3` | chat | 1M | — |
| DeepSeek V4.1 Flash | `accounts/fireworks/models/deepseek-v4p1-flash` | chat | 1M | — |
| Kimi K3 | `accounts/fireworks/models/kimi-k3` | chat | 1M | — |

## Quick start

### curl

```bash
export FIREWORKS_AI_API_KEY="your-key"
curl https://api.fireworks.ai/inference/v1/chat/completions \
  -H "Authorization: Bearer $FIREWORKS_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "accounts/fireworks/models/gpt-oss-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.fireworks.ai/inference/v1", api_key=os.environ["FIREWORKS_AI_API_KEY"])
reply = client.chat.completions.create(
    model="accounts/fireworks/models/gpt-oss-120b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-10-21 | Models no longer free | No longer offered on Fireworks serverless (official serverless pricing page, Oct 21 2026). |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Models no longer free | No longer served serverless on Fireworks (on-demand deployment only). |
| 2026-10-04 | Free models added | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Fireworks%20AI%20%28https%3A%2F%2Ffireworks.ai%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.fireworks.ai%2Finference%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2810%20RPM%20%28no%20payment%20method%29%20%2F%20up%20to%206%2C000%20RPM%20%28with%20card%20%2B%20credits%29%3B%20Credit-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
