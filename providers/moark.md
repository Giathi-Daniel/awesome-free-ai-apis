**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Moark (Gitee AI)

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> 100 free calls/day per user (free experience access token)

Gitee's model platform (formerly Gitee AI) serves 200+ open models through OpenAI- and Anthropic-compatible APIs. The official FAQ says that with the "免费体验访问令牌" (free experience access token) "每位用户每日拥有 100 次免费调用次数" (each user gets 100 free calls per day) on the featured models. (Details partly based on third-party sources; check the provider's own page before relying on it.)

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | Not published |
| Daily / monthly limit | 100 free calls/day per user (free experience access token) |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://api.moark.com/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | Yes (see provider docs) |
| Extra setup | None |
| Website | [https://moark.com/docs/FAQ](https://moark.com/docs/FAQ) |
| Get an API key | [https://moark.com/docs/FAQ](https://moark.com/docs/FAQ) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| DeepSeek V4 Flash 0731 | `deepseek-v4-flash-0731` | chat | — | — |
| GLM 5.3 Flash | `GLM-5.3-Flash` | chat | — | — |
| Qwen3.8 27B | `qwen3.8-27b` | chat | — | — |

## Quick start

### curl

```bash
export MOARK_API_KEY="your-key"
curl https://api.moark.com/v1/chat/completions \
  -H "Authorization: Bearer $MOARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3.8-27b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.moark.com/v1", api_key=os.environ["MOARK_API_KEY"])
reply = client.chat.completions.create(
    model="qwen3.8-27b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

This provider also documents an Anthropic-compatible (`/v1/messages`) endpoint: copy its URL from the provider's docs into `ANTHROPIC_BASE_URL`. Full walkthrough: [Claude Code with free models](../guides/claude-code-with-free-models.md).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Moark%20%28Gitee%20AI%29%20%28https%3A%2F%2Fmoark.com%2Fdocs%2FFAQ%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.moark.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%3B%20100%20free%20calls%2Fday%20per%20user%20%28free%20experience%20access%20token%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
