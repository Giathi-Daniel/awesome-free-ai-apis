**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# AnyAPI 🆕

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-2-D97757?style=flat-square)

> Free plan: 100K AnyTokens per day plus all models marked (free)

One OpenAI-compatible API for 400+ models. The $0 Free plan includes a daily allowance of 100K AnyTokens and unlimited use of the zero-priced "(free)" models in the playground; API calls on free models are rate-limited.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free plan: 100K AnyTokens per day plus all models marked (free) |
| Rate limit | Limited API calls on the Free plan (figures not published) |
| Daily / monthly limit | 100K AnyTokens/day |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.anyapi.ai/v1` |
| Native base URL | — |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://anyapi.ai/pricing](https://anyapi.ai/pricing) |
| Get an API key | [https://dash.anyapi.ai/](https://dash.anyapi.ai/) |
| Last verified | 2026-12-10 |

## Free models (2)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Qwen2.5 Coder 32B Instruct (free) | `qwen/qwen2.5-coder-32b-instruct:free` | chat | 131K | — |
| Gemma 3n 4B (free) | `google/gemma-3n-4b:free` | chat | 33K | — |

## Quick start

### curl

```bash
export ANYAPI_API_KEY="your-key"
curl https://api.anyapi.ai/v1/chat/completions \
  -H "Authorization: Bearer $ANYAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen/qwen2.5-coder-32b-instruct:free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.anyapi.ai/v1", api_key=os.environ["ANYAPI_API_KEY"])
reply = client.chat.completions.create(
    model="qwen/qwen2.5-coder-32b-instruct:free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-10 | New free provider | Free plan with 100K AnyTokens/day plus zero-priced (free) models. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20AnyAPI%20%28https%3A%2F%2Fanyapi.ai%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.anyapi.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Limited%20API%20calls%20on%20the%20Free%20plan%20%28figures%20not%20published%29%3B%20100K%20AnyTokens%2Fday%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
