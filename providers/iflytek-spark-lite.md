**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# iFlytek Spark Lite

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-1-D97757?style=flat-square)

> Not published (Lite is free)

iFlytek's Spark Lite is a lightweight Chinese LLM that the official HTTP API docs describe as "支持免费使用" (free to use). The endpoint works with the OpenAI SDK, using the APIPassword from the console as the Bearer key.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | Not published on the HTTP doc |
| Daily / monthly limit | Not published (Lite is free) |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://spark-api-open.xf-yun.com/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://www.xfyun.cn/doc/spark/HTTP调用文档.html](https://www.xfyun.cn/doc/spark/HTTP调用文档.html) |
| Get an API key | [https://www.xfyun.cn/doc/spark/HTTP调用文档.html](https://www.xfyun.cn/doc/spark/HTTP调用文档.html) |
| Last verified | 2026-12-10 |

## Free models (1)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Spark Lite | `lite` | chat | — | — |

## Quick start

### curl

```bash
export IFLYTEK_SPARK_LITE_API_KEY="your-key"
curl https://spark-api-open.xf-yun.com/v1/chat/completions \
  -H "Authorization: Bearer $IFLYTEK_SPARK_LITE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "lite", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://spark-api-open.xf-yun.com/v1", api_key=os.environ["IFLYTEK_SPARK_LITE_API_KEY"])
reply = client.chat.completions.create(
    model="lite",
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

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20iFlytek%20Spark%20Lite%20%28https%3A%2F%2Fwww.xfyun.cn%2Fdoc%2Fspark%2FHTTP%E8%B0%83%E7%94%A8%E6%96%87%E6%A1%A3.html%29.%20Base%20URL%3A%20https%3A%2F%2Fspark-api-open.xf-yun.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%20on%20the%20HTTP%20doc%3B%20Not%20published%20%28Lite%20is%20free%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
