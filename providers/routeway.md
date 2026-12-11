**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Routeway

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-1-D97757?style=flat-square)

> 200 requests/day

Unified OpenAI-compatible API to 100+ models. Models ending in :free are limited to 5 requests per minute and 200 requests per day; in November 2026 they include DeepSeek V4.1 Flash, MiniMax M3.1 Flash and Muse Glimmer 30B, plus several community Gemma 4 fine-tunes. Paid plans start at $6.99 per 2 weeks.

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | 5 RPM on :free models |
| Daily / monthly limit | 200 requests/day |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.routeway.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://routeway.ai/](https://routeway.ai/) |
| Get an API key | [https://routeway.ai/](https://routeway.ai/) |
| Last verified | 2026-12-10 |

## Free models (1)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| MiniMax M3.1 Flash (free) | `minimax-m3.1-flash:free` | chat | 42K | — |

## Quick start

### curl

```bash
export ROUTEWAY_API_KEY="your-key"
curl https://api.routeway.ai/v1/chat/completions \
  -H "Authorization: Bearer $ROUTEWAY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "minimax-m3.1-flash:free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.routeway.ai/v1", api_key=os.environ["ROUTEWAY_API_KEY"])
reply = client.chat.completions.create(
    model="minimax-m3.1-flash:free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-28 | Models no longer free | Not offered for free by Routeway any more. |
| 2026-11-23 | Models no longer free | No longer in Routeway's public model list. |
| 2026-11-04 | Models no longer free | No longer listed in api.routeway.ai/v1/models (Nov 4, 2026); replaced by DeepSeek V4.1 Flash. |
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Models no longer free | Paid on Routeway: no :free variant in its live catalog (Oct 21 2026). |
| 2026-10-13 | Free models added | — |
| 2026-10-04 | New free provider | — |

## Verification notes

Site loads (unified API for 280+ models). Free-tier numbers not re-verified. Model-list check: Public model list: 1 of 1 listed models not found (minimax-m3.1-flash:free).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Routeway%20%28https%3A%2F%2Frouteway.ai%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.routeway.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%285%20RPM%20on%20%3Afree%20models%3B%20200%20requests%2Fday%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
