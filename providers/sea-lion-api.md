**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# SEA-LION API

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-4-D97757?style=flat-square)

> Not published

AI Singapore's hosted API for its SEA-LION models, which are tuned for Southeast Asian languages. You sign in to the SEA-LION Playground with Google and create one "Trial API Key". The docs list no price for the key.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | 10 requests/minute per user (increase on request: sealion@aisingapore.org) |
| Daily / monthly limit | Not published |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.sea-lion.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://docs.sea-lion.ai/guides/inferencing/api](https://docs.sea-lion.ai/guides/inferencing/api) |
| Get an API key | [https://docs.sea-lion.ai/guides/inferencing/api](https://docs.sea-lion.ai/guides/inferencing/api) |
| Last verified | 2026-12-10 |

## Free models (4)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Qwen SEA-LION v4.5 27B Instruct | `aisingapore/Qwen-SEA-LION-v4.5-27B-IT` | chat | 262K | — |
| Llama SEA-LION v3.5 70B Reasoning | `aisingapore/Llama-SEA-LION-v3.5-70B-R` | chat | 128K | — |
| SEA-Guard (safety) | `aisingapore/SEA-Guard` | moderation | — | — |
| SEA-LION Embedding 600M | `aisingapore/SEA-LION-ModernBERT-Embedding-600M` | embedding | 8K | — |

## Quick start

### curl

```bash
export SEA_LION_API_API_KEY="your-key"
curl https://api.sea-lion.ai/v1/chat/completions \
  -H "Authorization: Bearer $SEA_LION_API_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "aisingapore/Qwen-SEA-LION-v4.5-27B-IT", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.sea-lion.ai/v1", api_key=os.environ["SEA_LION_API_API_KEY"])
reply = client.chat.completions.create(
    model="aisingapore/Qwen-SEA-LION-v4.5-27B-IT",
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

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20SEA-LION%20API%20%28https%3A%2F%2Fdocs.sea-lion.ai%2Fguides%2Finferencing%2Fapi%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.sea-lion.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2810%20requests%2Fminute%20per%20user%20%28increase%20on%20request%3A%20sealion%40aisingapore.org%29%3B%20Not%20published%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
