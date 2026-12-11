**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Kiosapi.id

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> 50 requests/day per account shared across free models, reset 07:00 WIB

An Indonesian OpenAI-compatible gateway with a daily free allowance on selected open models, separate from its prepaid models. Free inference runs on Cloudflare Workers AI. A verified email is required, and free requests never spend prepaid credit. (Details partly based on third-party sources; check the provider's own page before relying on it.)

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | 5 requests/minute (free models) |
| Daily / monthly limit | 50 requests/day per account shared across free models, reset 07:00 WIB |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.kiosapi.id/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://kiosapi.id/pricing](https://kiosapi.id/pricing) |
| Get an API key | [https://kiosapi.id/pricing](https://kiosapi.id/pricing) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GLM 4.7 Flash | `zai/glm-4.7-flash` | chat | — | — |
| Gemma 4 26B | `google/gemma-4-26b` | chat | — | — |
| SEA-LION 27B | `aisingapore/sea-lion-27b` | chat | — | — |

## Quick start

### curl

```bash
export KIOSAPI_ID_API_KEY="your-key"
curl https://api.kiosapi.id/v1/chat/completions \
  -H "Authorization: Bearer $KIOSAPI_ID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "zai/glm-4.7-flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.kiosapi.id/v1", api_key=os.environ["KIOSAPI_ID_API_KEY"])
reply = client.chat.completions.create(
    model="zai/glm-4.7-flash",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-28 | Models no longer free | Not in Kiosapi.id's public model catalog any more. |
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Kiosapi.id%20%28https%3A%2F%2Fkiosapi.id%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.kiosapi.id%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%285%20requests%2Fminute%20%28free%20models%29%3B%2050%20requests%2Fday%20per%20account%20shared%20across%20free%20models%2C%20reset%2007%3A00%20WIB%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
