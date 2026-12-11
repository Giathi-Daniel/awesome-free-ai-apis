**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Token Harbor

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> Free allowance, resets on a rolling 7-day period

Token Harbor is a unified OpenAI- and Anthropic-compatible API gateway with one key, per-token pay-as-you-go pricing and optional Pass subscriptions. The $0 Free plan (no card) includes a free allowance that resets on a rolling 7-day period and a rotating lineup of free models (currently MiMo V2.6 Flash, DeepSeek V4.1 Flash and TH-Rudder). Free models must be enabled in the dashboard; while enabled, prompts and responses may be retained for diagnostics and model improvement.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | 60 requests/min and 1,800/hour per account (100/min, 3,000/hour per IP) |
| Daily / monthly limit | Free allowance, resets on a rolling 7-day period |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://tokenharbor.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | Yes (see provider docs) |
| Extra setup | None |
| Website | [https://tokenharbor.ai](https://tokenharbor.ai) |
| Get an API key | [https://tokenharbor.ai](https://tokenharbor.ai) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash:free` | chat | — | — |
| MiMo V2.6 Flash | `mimo-v2.6-flash:free` | chat | — | — |
| TH-Rudder | `th-rudder` | chat | — | — |

## Quick start

### curl

```bash
export TOKEN_HARBOR_API_KEY="your-key"
curl https://tokenharbor.ai/v1/chat/completions \
  -H "Authorization: Bearer $TOKEN_HARBOR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-v4.1-flash:free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://tokenharbor.ai/v1", api_key=os.environ["TOKEN_HARBOR_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4.1-flash:free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

This provider also documents an Anthropic-compatible (`/v1/messages`) endpoint: copy its URL from the provider's docs into `ANTHROPIC_BASE_URL`. Full walkthrough: [Claude Code with free models](../guides/claude-code-with-free-models.md).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-10-13 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Token%20Harbor%20%28https%3A%2F%2Ftokenharbor.ai%29.%20Base%20URL%3A%20https%3A%2F%2Ftokenharbor.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2860%20requests%2Fmin%20and%201%2C800%2Fhour%20per%20account%20%28100%2Fmin%2C%203%2C000%2Fhour%20per%20IP%29%3B%20Free%20allowance%2C%20resets%20on%20a%20rolling%207-day%20period%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
