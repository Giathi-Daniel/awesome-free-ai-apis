**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Cerebras

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Card-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-2-D97757?style=flat-square)

> $5 after adding a verified payment method (expires after 30 days); Duration: 30 days

Cerebras Systems offers the world's fastest AI inference service, powered by the Wafer-Scale Engine (WSE-3). It delivers instant speed for open-source models, making it ideal for real-time applications and complex reasoning tasks. As of August 2026, the no-card free tier has ended — new accounts get $5 in free credits after adding a verified payment method, expiring 30 days after they're granted. API access stays inactive until a payment method is added.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | $5 after adding a verified payment method (expires after 30 days); Duration: 30 days |
| Rate limit | 5 RPM, 30K uncached / 90K total TPM, 1M tokens per hour and per day (Free Trial) |
| Daily / monthly limit | 1M tokens/day |
| Sign-up | Credit card required (usually not charged) |
| Credit card | Required (usually not charged) |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.cerebras.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://cerebras.ai/inference](https://cerebras.ai/inference) |
| Get an API key | [https://cerebras.ai/inference](https://cerebras.ai/inference) |
| Last verified | 2026-12-10 |

## Free models (2)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GPT OSS 120B | `gpt-oss-120b` | chat | 128K | — |
| Qwen 3.8 27B | `qwen-3.8-27b` | chat | 128K | — |

## Quick start

### curl

```bash
export CEREBRAS_API_KEY="your-key"
curl https://api.cerebras.ai/v1/chat/completions \
  -H "Authorization: Bearer $CEREBRAS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.cerebras.ai/v1", api_key=os.environ["CEREBRAS_API_KEY"])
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
| 2026-10-04 | Models no longer free | Deprecated by Cerebras (replacement: GPT OSS 120B). |
| 2026-10-04 | Free models added | — |

## Verification notes

Confirmed 2026-12-10 on official docs: $5 free-trial credits, need a verified payment method, expire 30 days after grant. Docs say there is NO permanently free tier, so it is correctly a one-time trial.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Cerebras%20%28https%3A%2F%2Fcerebras.ai%2Finference%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.cerebras.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%285%20RPM%2C%2030K%20uncached%20%2F%2090K%20total%20TPM%2C%201M%20tokens%20per%20hour%20and%20per%20day%20%28Free%20Trial%29%3B%201M%20tokens%2Fday%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
