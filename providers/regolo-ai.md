**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Regolo.ai

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> 30-day trial, 1M tokens/day, no card; Duration: 30 days

Regolo.ai is an Italian, EU-hosted inference platform with zero data retention. New accounts get a 30-day free trial with no credit card: full access to all core models with up to 1M tokens per day, including GPT-OSS 120B, Qwen3.8 27B, Gemma 4 31B, GLM-5.2, Mistral Small 4 and Apertus 70B. After 30 days you choose a subscription or pay-as-you-go.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | 30-day trial, 1M tokens/day, no card; Duration: 30 days |
| Rate limit | Not published (trial) |
| Daily / monthly limit | 1M tokens per day during the 30-day trial |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.regolo.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://regolo.ai](https://regolo.ai) |
| Get an API key | [https://regolo.ai](https://regolo.ai) |
| Last verified | 2026-12-10 |

## Free models (6)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GPT-OSS 120B | `gpt-oss-120b` | chat | 128K | — |
| Qwen3.8 27B | `qwen3.8-27b` | chat | — | — |
| Gemma 4 31B | `gemma4-31b` | chat | — | — |
| GLM-5.2 | `glm5.2` | chat | — | — |
| Mistral Small 4 119B | `mistral-small-4-119b` | chat | — | — |
| Apertus 70B | `apertus-70b` | chat | — | — |

## Quick start

### curl

```bash
export REGOLO_AI_API_KEY="your-key"
curl https://api.regolo.ai/v1/chat/completions \
  -H "Authorization: Bearer $REGOLO_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.regolo.ai/v1", api_key=os.environ["REGOLO_AI_API_KEY"])
reply = client.chat.completions.create(
    model="gpt-oss-120b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | New free provider | — |

## Verification notes

Site loads (OpenAI-compatible, EU-hosted). Trial terms not re-verified.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Regolo.ai%20%28https%3A%2F%2Fregolo.ai%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.regolo.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%20%28trial%29%3B%201M%20tokens%20per%20day%20during%20the%2030-day%20trial%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
