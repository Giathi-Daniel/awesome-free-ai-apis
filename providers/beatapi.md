**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# BeatAPI 🆕

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> 3 free text models for a limited time, no top-up needed

Agent gateway with discounted paid models and three free model variants: DeepSeek V4.1 Flash, GLM-5.3-Flash and Hunyuan HY4 Flash. Free access is offered for a limited time and may be withdrawn.

> [!WARNING]
> - The base URL comes from the provider's integration docs. Confirm it in your dashboard if a call fails.
> - The provider calls this free offer limited-time. It may end without notice.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | 3 free text models for a limited time, no top-up needed |
| Rate limit | 1 successful free request/minute before the first top-up (up to 10 after) |
| Daily / monthly limit | Daily allowance (may change) |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.beatapi.io/v1` |
| Native base URL | — |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://beatapi.io](https://beatapi.io) |
| Get an API key | [https://beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| DeepSeek V4.1 Flash (free) | `deepseek-v4.1-flash-free` | chat | — | — |
| GLM-5.3-Flash (free) | `glm-5.3-flash-free` | chat | — | — |
| Hunyuan HY4 Flash (free) | `hy4-flash-free` | chat | — | — |

## Quick start

### curl

```bash
export BEATAPI_API_KEY="your-key"
curl https://api.beatapi.io/v1/chat/completions \
  -H "Authorization: Bearer $BEATAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-v4.1-flash-free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.beatapi.io/v1", api_key=os.environ["BEATAPI_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4.1-flash-free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-10 | New free provider | DeepSeek V4.1 Flash, GLM-5.3-Flash and Hunyuan HY4 Flash free for a limited time. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20BeatAPI%20%28https%3A%2F%2Fbeatapi.io%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.beatapi.io%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%281%20successful%20free%20request%2Fminute%20before%20the%20first%20top-up%20%28up%20to%2010%20after%29%3B%20Daily%20allowance%20%28may%20change%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
