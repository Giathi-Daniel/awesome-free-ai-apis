**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Aion Labs

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> Daily free credit allowance (amount not published by Aion Labs)

Aion Labs offers its own Aion models through an OpenAI-compatible API and a browser chat. The $0 Free tier gives a daily credit allowance to try agent jobs, the API and chat, with no credit card. Aion Labs does not publish the exact daily amount (third-party sites report about 15 RPM and 20K tokens/day), so verify before relying on it.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | Not published (daily credit allowance) |
| Daily / monthly limit | Daily free credit allowance (amount not published by Aion Labs) |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.aionlabs.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://www.aionlabs.ai/pricing/](https://www.aionlabs.ai/pricing/) |
| Get an API key | [https://www.aionlabs.ai/pricing/](https://www.aionlabs.ai/pricing/) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Aion 2.0 | `aion-labs/aion-2.0` | chat | 131K | — |
| Aion 3.0 Mini | `aion-labs/aion-3.0-mini` | chat | 131K | — |
| Aion 3.5 Mini | `aion-labs/aion-3.5-mini` | chat | 262K | — |

## Quick start

### curl

```bash
export AION_LABS_API_KEY="your-key"
curl https://api.aionlabs.ai/v1/chat/completions \
  -H "Authorization: Bearer $AION_LABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "aion-labs/aion-2.0", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.aionlabs.ai/v1", api_key=os.environ["AION_LABS_API_KEY"])
reply = client.chat.completions.create(
    model="aion-labs/aion-2.0",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-10-21 | Free models added | — |
| 2026-08-19 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Aion%20Labs%20%28https%3A%2F%2Fwww.aionlabs.ai%2Fpricing%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.aionlabs.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%20%28daily%20credit%20allowance%29%3B%20Daily%20free%20credit%20allowance%20%28amount%20not%20published%20by%20Aion%20Labs%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
