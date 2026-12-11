**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Sail Research

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Card-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> $5 free credits every month (payment method attached); Duration: Monthly, renewing

A low-cost inference API for open models, aimed at long-running agents, with optional "completion windows" (balanced/flex) that cut prices by trading latency. The Free plan gives "$5/month in free credits when you attach a payment method". (Details partly based on third-party sources; check the provider's own page before relying on it.)

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | $5 free credits every month (payment method attached); Duration: Monthly, renewing |
| Rate limit | Not published for Free plan (most relaxed on flex window) |
| Daily / monthly limit | Credit-based |
| Sign-up | Credit card required (usually not charged) |
| Credit card | Required (usually not charged) |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.sailresearch.com/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://docs.sailresearch.com/pricing](https://docs.sailresearch.com/pricing) |
| Get an API key | [https://docs.sailresearch.com/pricing](https://docs.sailresearch.com/pricing) |
| Last verified | 2026-12-10 |

## Free models (6)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Kimi K3 | `moonshotai/Kimi-K3` | chat | — | — |
| GLM 5.3 | `zai-org/GLM-5.3` | chat | — | — |
| GLM 5.3 Flash | `zai-org/GLM-5.3-Flash` | chat | — | — |
| DeepSeek V4.1 Flash 1017 | `deepseek-ai/DeepSeek-V4.1-Flash-1017` | chat | — | — |
| DeepSeek V4 Pro 0813 | `deepseek-ai/DeepSeek-V4-Pro-0813` | chat | — | — |
| Gemma 4 31B IT | `google/gemma-4-31B-it` | chat | — | — |

## Quick start

### curl

```bash
export SAIL_RESEARCH_API_KEY="your-key"
curl https://api.sailresearch.com/v1/chat/completions \
  -H "Authorization: Bearer $SAIL_RESEARCH_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-ai/DeepSeek-V4.1-Flash-1017", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.sailresearch.com/v1", api_key=os.environ["SAIL_RESEARCH_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4.1-Flash-1017",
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

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Sail%20Research%20%28https%3A%2F%2Fdocs.sailresearch.com%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.sailresearch.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%20for%20Free%20plan%20%28most%20relaxed%20on%20flex%20window%29%3B%20Credit-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
