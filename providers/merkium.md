**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Merkium 🆕

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-7-D97757?style=flat-square)

> All of Merkium's own models are available through the API at no charge

Dutch provider serving its own model family (Ganymede, Pluto, Ceres) through an OpenAI-compatible API. The official pricing page says current models are free; pricing may change.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | All of Merkium's own models are available through the API at no charge |
| Rate limit | 30 requests/minute per API key (HTTP 429 with Retry-After) |
| Daily / monthly limit | Not published |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://chat.merkium.nl/api/v1` |
| Native base URL | — |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://www.merkium.nl/pricing](https://www.merkium.nl/pricing) |
| Get an API key | [https://chat.merkium.nl](https://chat.merkium.nl) |
| Last verified | 2026-12-10 |

## Free models (7)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Ganymede 1.1 | `ganymede-1.1` | chat | — | — |
| Pluto 1.2 Flash | `pluto-1.2-flash` | chat | — | — |
| Pluto 1.2 Pro | `pluto-1.2-pro` | chat | — | — |
| Ceres 1.0 | `ceres-1.0` | chat | — | — |
| Ceres 1.0 Pro | `ceres-1.0-pro` | chat | — | — |
| Pluto 1.1 Flash | `pluto-1.1-flash` | chat | — | — |
| Pluto 1.1 Pro | `pluto-1.1-pro` | chat | — | — |

## Quick start

### curl

```bash
export MERKIUM_API_KEY="your-key"
curl https://chat.merkium.nl/api/v1/chat/completions \
  -H "Authorization: Bearer $MERKIUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "ganymede-1.1", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://chat.merkium.nl/api/v1", api_key=os.environ["MERKIUM_API_KEY"])
reply = client.chat.completions.create(
    model="ganymede-1.1",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-10 | New free provider | Its own Ganymede, Pluto and Ceres models free through the API, 30 RPM per key. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Merkium%20%28https%3A%2F%2Fwww.merkium.nl%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fchat.merkium.nl%2Fapi%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2830%20requests%2Fminute%20per%20API%20key%20%28HTTP%20429%20with%20Retry-After%29%3B%20Not%20published%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
