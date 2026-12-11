**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Hyperbolic

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> $1 after phone verification (Free Tier); Duration: One-time

Hyperbolic is a GPU cloud that relaunched its serverless inference API in October 2026 at https://api.hyperbolic.ai/inference/v1 (the old api.hyperbolic.xyz endpoint and its model ids are retired). Free Tier accounts can call the API after verifying a phone number, which also adds a one-time $1 credit; the Pro plan starts with a $5 deposit. Models include DeepSeek V4 Flash, DeepSeek V4.1 Flash, GLM-5.3 Flash, MiMo V2.6 Flash and Qwen3.8 27B, OpenAI-compatible, 300 requests per minute per key.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | $1 after phone verification (Free Tier); Duration: One-time |
| Rate limit | 300 requests/minute per API key |
| Daily / monthly limit | Credit-based |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://api.hyperbolic.ai/inference/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://app.hyperbolic.xyz/](https://app.hyperbolic.xyz/) |
| Get an API key | [https://app.hyperbolic.xyz/](https://app.hyperbolic.xyz/) |
| Last verified | 2026-12-10 |

## Free models (5)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| DeepSeek V4 Flash 0731 | `deepseek-v4-flash-0731` | chat | — | — |
| Qwen3.8 27B | `qwen3.8-27b` | chat | — | — |
| MiMo V2.6 Flash | `mimo-v2.6-flash` | chat | — | — |
| GLM-5.3 Flash | `glm-5.3-flash` | chat | — | — |
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash` | chat | — | — |

## Quick start

### curl

```bash
export HYPERBOLIC_API_KEY="your-key"
curl https://api.hyperbolic.ai/inference/v1/chat/completions \
  -H "Authorization: Bearer $HYPERBOLIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-v4.1-flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.hyperbolic.ai/inference/v1", api_key=os.environ["HYPERBOLIC_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4.1-flash",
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
| 2026-11-04 | Free models added | — |
| 2026-10-04 | Free tier ended | Hyperbolic retired its serverless inference API and playground; requests to the old models no longer work. Only GPU rentals remain. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Hyperbolic%20%28https%3A%2F%2Fapp.hyperbolic.xyz%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.hyperbolic.ai%2Finference%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28300%20requests%2Fminute%20per%20API%20key%3B%20Credit-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
