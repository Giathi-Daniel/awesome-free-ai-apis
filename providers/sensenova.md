**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# SenseNova (SenseTime)

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-1-D97757?style=flat-square)

> Not published (\"限时放量\" during public beta)

SenseTime's SenseNova Token Plan has a "Free · 公测" (public beta) plan at ¥0/month. The official page says "公测期完全免费开放，付费档位即将上线" (fully free during the public beta, paid tiers coming soon). It covers the native multimodal SenseNova 6.8 Flash Lite and U1 Fast models. (Details partly based on third-party sources; check the provider's own page before relying on it.)

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | Not published |
| Daily / monthly limit | Not published (\"限时放量\" during public beta) |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://token.sensenova.cn/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://www.sensenova.cn/token-plan](https://www.sensenova.cn/token-plan) |
| Get an API key | [https://www.sensenova.cn/token-plan](https://www.sensenova.cn/token-plan) |
| Last verified | 2026-12-10 |

## Free models (1)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| SenseNova 6.8 Flash Lite | `sensenova-6.8-flash-lite` | chat | — | — |

## Quick start

### curl

```bash
export SENSENOVA_API_KEY="your-key"
curl https://token.sensenova.cn/v1/chat/completions \
  -H "Authorization: Bearer $SENSENOVA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "sensenova-6.8-flash-lite", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://token.sensenova.cn/v1", api_key=os.environ["SENSENOVA_API_KEY"])
reply = client.chat.completions.create(
    model="sensenova-6.8-flash-lite",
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

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20SenseNova%20%28SenseTime%29%20%28https%3A%2F%2Fwww.sensenova.cn%2Ftoken-plan%29.%20Base%20URL%3A%20https%3A%2F%2Ftoken.sensenova.cn%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%3B%20Not%20published%20%28%5C%22%E9%99%90%E6%97%B6%E6%94%BE%E9%87%8F%5C%22%20during%20public%20beta%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
