**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# SiliconFlow

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-7-D97757?style=flat-square)

> $1; Duration: One-time (starter credit for all accounts)

Chinese inference platform. The free ($0) models, such as Qwen3-8B, GLM-4-9B and DeepSeek-R1 distills, are on the China platform (siliconflow.cn, phone verification with a Chinese mobile number). The international site (siliconflow.com) has no $0 models, only a $1 starter credit.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | $1; Duration: One-time (starter credit for all accounts) |
| Rate limit | Fixed limits on free models, shown in the console after login |
| Daily / monthly limit | Not published on the public site |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://api.siliconflow.cn/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://www.siliconflow.cn/pricing](https://www.siliconflow.cn/pricing) |
| Get an API key | [https://www.siliconflow.cn/pricing](https://www.siliconflow.cn/pricing) |
| Last verified | 2026-12-10 |

## Free models (7)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GLM-Z1 9B | `THUDM/GLM-Z1-9B-0414` | chat | — | — |
| Qwen2.5 7B Instruct | `Qwen/Qwen2.5-7B-Instruct` | chat | — | — |
| Xing4.0 29B A4B | `XingChenAGI/Xing4.0-29B` | chat | 256K | — |
| GLM-4 9B 0414 | `THUDM/GLM-4-9B-0414` | chat | 32K | — |
| DeepSeek R1 0528 Qwen3 8B | `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` | chat | 131K | — |
| Qwen3.5 4B | `Qwen/Qwen3.5-4B` | chat | 262K | — |
| Qwen3 8B | `Qwen/Qwen3-8B` | chat | 128K | — |

## Quick start

### curl

```bash
export SILICONFLOW_API_KEY="your-key"
curl https://api.siliconflow.cn/v1/chat/completions \
  -H "Authorization: Bearer $SILICONFLOW_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "THUDM/GLM-Z1-9B-0414", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.siliconflow.cn/v1", api_key=os.environ["SILICONFLOW_API_KEY"])
reply = client.chat.completions.create(
    model="THUDM/GLM-Z1-9B-0414",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-10-21 | Models no longer free | SiliconFlow's price table now lists GLM-5.3-Flash as paid (CNY 0.80 in / 2.80 out per 1M) (Oct 21 2026). |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Models no longer free | No longer on SiliconFlow's pricing page. |
| 2026-10-13 | Free models added | — |
| 2026-10-04 | Free models added | — |
| 2026-08-19 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20SiliconFlow%20%28https%3A%2F%2Fwww.siliconflow.cn%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.siliconflow.cn%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Fixed%20limits%20on%20free%20models%2C%20shown%20in%20the%20console%20after%20login%3B%20Not%20published%20on%20the%20public%20site%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
