**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# UncensoredLabs

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-8-D97757?style=flat-square)

> Free trial access for new accounts (amount not published)

> [!WARNING]
> - The provider does not publish the size of the free credit. Check your console after sign-up.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | Free trial access for new accounts (amount not published) |
| Rate limit | Not published (HTTP 429 with Retry-After when limited) |
| Daily / monthly limit | No daily quota published |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://uncensoredlabs.dev/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://uncensoredlabs.dev/](https://uncensoredlabs.dev/) |
| Get an API key | [https://uncensoredlabs.dev/](https://uncensoredlabs.dev/) |
| Last verified | 2026-12-10 |

## Free models (8)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 | `deepseek-v4.1-flash-fast` | chat | 1M | — |
| DeepSeek V4.1 Flash 1017 Abliterated | `deepseek-v4.1-flash-1017-abliterated` | chat | 1M | — |
| DeepSeek V4.1 Flash 1017 Fast Abliterated | `deepseek-v4.1-flash-abliterated-fast` | chat | 1M | — |
| MiniMax M3.1 Flash | `minimax-m3.1-flash` | chat | 1M | — |
| Kimi K3.1 Pro | `kimi-k3.1-pro` | chat | 1M | — |
| Kimi K3.1 Pro Abliterated | `kimi-k3.1-pro-abliterated` | chat | 1M | — |
| GLM-5.3 Abliterated | `glm-5.3-abliterated` | chat | 1M | — |
| GLM-5.3 Flash Abliterated | `glm-5.3-flash-abliterated` | chat | 1M | — |

## Quick start

### curl

```bash
export UNCENSOREDLABS_API_KEY="your-key"
curl https://uncensoredlabs.dev/v1/chat/completions \
  -H "Authorization: Bearer $UNCENSOREDLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "deepseek-v4.1-flash-fast", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://uncensoredlabs.dev/v1", api_key=os.environ["UNCENSOREDLABS_API_KEY"])
reply = client.chat.completions.create(
    model="deepseek-v4.1-flash-fast",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-03 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20UncensoredLabs%20%28https%3A%2F%2Funcensoredlabs.dev%2F%29.%20Base%20URL%3A%20https%3A%2F%2Funcensoredlabs.dev%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%20%28HTTP%20429%20with%20Retry-After%20when%20limited%29%3B%20No%20daily%20quota%20published%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
