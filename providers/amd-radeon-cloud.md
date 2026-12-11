**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# AMD Radeon Cloud (Token Factory)

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-7-D97757?style=flat-square)

> Daily cap in points (pts), per account; resets 00:00 UTC+8

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | 20 RPM per account, 30 RPM per API key, 120 RPM per IP, 8 concurrent requests per key |
| Daily / monthly limit | Daily cap in points (pts), per account; resets 00:00 UTC+8 |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://developer.amd.com.cn/radeon/api/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://developer.amd.com.cn/radeon/tokenfactory](https://developer.amd.com.cn/radeon/tokenfactory) |
| Get an API key | [https://developer.amd.com.cn/radeon/tokenfactory](https://developer.amd.com.cn/radeon/tokenfactory) |
| Last verified | 2026-12-10 |

## Free models (7)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GLM-5.3-Flash | `GLM-5.3-Flash` | chat | — | — |
| MiMo-V2.6-Flash | `MiMo-V2.6-Flash` | chat | — | — |
| Qwen3.8-Flash-Next | `Qwen3.8-Flash-Next` | chat | — | — |
| DeepSeek-V4.1-Flash | `DeepSeek-V4.1-Flash` | chat | — | — |
| MiniCPM-V-4.7-35B-A3B | `MiniCPM-V-4.7-35B-A3B` | chat | — | — |
| Gemma-4-31B-IT | `Gemma-4-31B-IT` | chat | — | — |
| Qwen3.8-27B | `Qwen3.8-27B` | chat | — | — |

## Quick start

### curl

```bash
export AMD_RADEON_CLOUD_API_KEY="your-key"
curl https://developer.amd.com.cn/radeon/api/v1/chat/completions \
  -H "Authorization: Bearer $AMD_RADEON_CLOUD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "DeepSeek-V4.1-Flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://developer.amd.com.cn/radeon/api/v1", api_key=os.environ["AMD_RADEON_CLOUD_API_KEY"])
reply = client.chat.completions.create(
    model="DeepSeek-V4.1-Flash",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-21 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20AMD%20Radeon%20Cloud%20%28Token%20Factory%29%20%28https%3A%2F%2Fdeveloper.amd.com.cn%2Fradeon%2Ftokenfactory%29.%20Base%20URL%3A%20https%3A%2F%2Fdeveloper.amd.com.cn%2Fradeon%2Fapi%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2820%20RPM%20per%20account%2C%2030%20RPM%20per%20API%20key%2C%20120%20RPM%20per%20IP%2C%208%20concurrent%20requests%20per%20key%3B%20Daily%20cap%20in%20points%20%28pts%29%2C%20per%20account%3B%20resets%2000%3A00%20UTC%2B8%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
