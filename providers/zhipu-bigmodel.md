**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Zhipu BigModel (China)

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> Not published

Zhipu's mainland-China platform (separate from z.ai international) marks a set of Flash models as "免费" (free) in its model overview, including GLM-4.7-Flash with a 200K context. It also offers free CogView-3-Flash image and CogVideoX-Flash video models.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | Low concurrency on free Flash models (GLM-4.7-Flash reported at 1 concurrent request) |
| Daily / monthly limit | Not published |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://open.bigmodel.cn/api/paas/v4` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://docs.bigmodel.cn/cn/guide/start/model-overview](https://docs.bigmodel.cn/cn/guide/start/model-overview) |
| Get an API key | [https://docs.bigmodel.cn/cn/guide/start/model-overview](https://docs.bigmodel.cn/cn/guide/start/model-overview) |
| Last verified | 2026-12-10 |

## Free models (6)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GLM-4.7-Flash | `glm-4.7-flash` | chat | 200K | — |
| GLM-4.5-Flash | `glm-4.5-flash` | chat | 128K | — |
| GLM-4-Flash-250414 | `glm-4-flash-250414` | chat | 128K | — |
| GLM-4.6V-Flash (vision) | `glm-4.6v-flash` | chat | 128K | ✅ |
| GLM-4.1V-Thinking-Flash | `glm-4.1v-thinking-flash` | chat | 64K | ✅ |
| GLM-4V-Flash | `glm-4v-flash` | chat | 16K | — |

## Quick start

### curl

```bash
export ZHIPU_BIGMODEL_API_KEY="your-key"
curl https://open.bigmodel.cn/api/paas/v4/chat/completions \
  -H "Authorization: Bearer $ZHIPU_BIGMODEL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "glm-4.7-flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://open.bigmodel.cn/api/paas/v4", api_key=os.environ["ZHIPU_BIGMODEL_API_KEY"])
reply = client.chat.completions.create(
    model="glm-4.7-flash",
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

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Zhipu%20BigModel%20%28China%29%20%28https%3A%2F%2Fdocs.bigmodel.cn%2Fcn%2Fguide%2Fstart%2Fmodel-overview%29.%20Base%20URL%3A%20https%3A%2F%2Fopen.bigmodel.cn%2Fapi%2Fpaas%2Fv4.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Low%20concurrency%20on%20free%20Flash%20models%20%28GLM-4.7-Flash%20reported%20at%201%20concurrent%20request%29%3B%20Not%20published%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
