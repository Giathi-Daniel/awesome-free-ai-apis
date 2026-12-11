**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Qwen (Alibaba)

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-4-D97757?style=flat-square)

> ~1M tokens per model, 90 days (Singapore; newer models only since Oct 29, 2026); Duration: One-time per model

Alibaba Cloud Model Studio, home of the Qwen model family. New users in the Singapore region get a one-time free quota of typically 1M tokens per model, valid for 90 days. On October 29, 2026 Alibaba removed the free quota from older models (Qwen-Max, Qwen-Plus, Qwen3.6-Plus and others); newer models such as Qwen3.8 Flash, Qwen3.8 Max and Qwen3.7 Plus still get it. OpenAI-compatible endpoint: https://dashscope-intl.aliyuncs.com/compatible-mode/v1.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | ~1M tokens per model, 90 days (Singapore; newer models only since Oct 29, 2026); Duration: One-time per model |
| Rate limit | 60 RPM |
| Daily / monthly limit | Credit-based |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` |
| Native base URL | `https://dashscope-intl.aliyuncs.com/api/v1` |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://bailian.console.alibabacloud.com/](https://bailian.console.alibabacloud.com/) |
| Get an API key | [https://bailian.console.alibabacloud.com/](https://bailian.console.alibabacloud.com/) |
| Last verified | 2026-12-10 |

## Free models (4)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Qwen3.8 Flash | `qwen3.8-flash` | chat | — | — |
| Qwen3.7 Plus | `qwen3.7-plus` | chat | — | — |
| Qwen3.8 Max | `qwen3.8-max` | chat | — | — |
| Qwen3.7 Max | `qwen3.7-max` | chat | — | — |

## Quick start

### curl

```bash
export QWEN_API_KEY="your-key"
curl https://dashscope-intl.aliyuncs.com/compatible-mode/v1/chat/completions \
  -H "Authorization: Bearer $QWEN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3.8-flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1", api_key=os.environ["QWEN_API_KEY"])
reply = client.chat.completions.create(
    model="qwen3.8-flash",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | Models no longer free | Alibaba Cloud removed the new-user free quota for this model on Oct 29, 2026 (Model Studio "new free quota" page). |
| 2026-10-13 | Models no longer free | Not a valid Model Studio model id (absent from the official model list). |
| 2026-10-13 | Free models added | — |
| 2026-10-04 | Free models added | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Qwen%20%28Alibaba%29%20%28https%3A%2F%2Fbailian.console.alibabacloud.com%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fdashscope-intl.aliyuncs.com%2Fcompatible-mode%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2860%20RPM%3B%20Credit-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
