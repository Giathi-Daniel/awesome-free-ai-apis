**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Inception Labs

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> 100M tokens; Duration: One-time (new accounts)

Inception Labs builds Mercury, diffusion-based language models that generate many tokens in parallel and are among the fastest available. Every new account or API key gets 100 million free tokens with no payment details required (raised from 10M on October 19, 2026, with 10x higher free-tier rate limits); you add billing only when they run low. It is a one-time sign-up grant, not a monthly allowance. OpenAI-compatible API.

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | 100M tokens; Duration: One-time (new accounts) |
| Rate limit | 1,000 RPM, 1M input tokens/min, 100K output tokens/min (Free Tier) |
| Daily / monthly limit | No daily cap: one-time 100M token grant |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.inceptionlabs.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://www.inceptionlabs.ai/](https://www.inceptionlabs.ai/) |
| Get an API key | [https://www.inceptionlabs.ai/](https://www.inceptionlabs.ai/) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Mercury 3 | `mercury-3` | chat | 1M | — |
| Mercury 2.5 | `mercury-2.5` | chat | 260K | — |
| Mercury 2 | `mercury-2` | chat | 128K | — |

## Quick start

### curl

```bash
export INCEPTION_LABS_API_KEY="your-key"
curl https://api.inceptionlabs.ai/v1/chat/completions \
  -H "Authorization: Bearer $INCEPTION_LABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "mercury-3", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.inceptionlabs.ai/v1", api_key=os.environ["INCEPTION_LABS_API_KEY"])
reply = client.chat.completions.create(
    model="mercury-3",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-10-21 | New free provider | — |

## Verification notes

Model-list check: Public model list: 2 of 3 listed models not found (mercury-2.5, mercury-2).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Inception%20Labs%20%28https%3A%2F%2Fwww.inceptionlabs.ai%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.inceptionlabs.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%281%2C000%20RPM%2C%201M%20input%20tokens%2Fmin%2C%20100K%20output%20tokens%2Fmin%20%28Free%20Tier%29%3B%20No%20daily%20cap%3A%20one-time%20100M%20token%20grant%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
