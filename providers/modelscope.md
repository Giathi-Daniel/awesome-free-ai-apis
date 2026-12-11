**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# ModelScope

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-21-D97757?style=flat-square)

> Counted in Magicubes: about 0.5, 1 or 2 per call depending on model size

Alibaba's open model-hub inference platform (distinct from Qwen/DashScope) — offers 2,000 free API requests per day (500/day per model), with early access to the newest Qwen releases. No credit card, but requires an Alibaba Cloud account with real-name/phone verification, which in practice is real friction for international users.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | Concurrency limited dynamically according to platform load |
| Daily / monthly limit | Counted in Magicubes: about 0.5, 1 or 2 per call depending on model size |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://api-inference.modelscope.cn/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://modelscope.cn](https://modelscope.cn) |
| Get an API key | [https://modelscope.cn](https://modelscope.cn) |
| Last verified | 2026-12-10 |

## Free models (21)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Qwen3.8 27B | `Qwen/Qwen3.8-27B` | chat | — | — |
| Nex N2.5 Pro | `nex-agi/Nex-N2.5-Pro` | chat | — | — |
| LongCat Flash Lite | `meituan-longcat/LongCat-Flash-Lite` | chat | — | — |
| ERNIE 4.5 300B A47B | `PaddlePaddle/ERNIE-4.5-300B-A47B-PT` | chat | — | — |
| Intern-S2 Preview | `Shanghai_AI_Laboratory/Intern-S2-Preview` | chat | — | — |
| InternVL3.5 241B A28B | `OpenGVLab/InternVL3_5-241B-A28B` | chat | — | ✅ |
| GLM-4.7 Flash | `ZhipuAI/GLM-4.7-Flash` | chat | — | — |
| Step 3.5 Flash | `stepfun-ai/Step-3.5-Flash` | chat | — | — |
| Qwen3.5 122B A10B | `Qwen/Qwen3.5-122B-A10B` | chat | — | — |
| Qwen3.5 35B A3B | `Qwen/Qwen3.5-35B-A3B` | chat | — | — |
| Qwen3.5 27B | `Qwen/Qwen3.5-27B` | chat | — | — |
| Qwen3.8 Flash Next | `Qwen/Qwen3.8-Flash-Next` | chat | — | — |
| DeepSeek V4 Pro 0813 | `deepseek-ai/DeepSeek-V4-Pro-0813` | chat | — | — |
| DeepSeek V4 Flash 0731 | `deepseek-ai/DeepSeek-V4-Flash-0731` | chat | — | — |
| Step 5 Preview | `stepfun-ai/Step-5-Preview` | chat | — | — |
| DeepSeek V4.1 Flash (1017) | `deepseek-ai/DeepSeek-V4.1-Flash-1017` | chat | — | — |
| Step 3.7 Flash | `stepfun-ai/Step-3.7-Flash` | chat | — | — |
| MiniMax M3 | `MiniMax/MiniMax-M3` | chat | — | — |
| GLM-5.2 | `ZhipuAI/GLM-5.2` | chat | — | — |
| DeepSeek V4.1 Flash | `deepseek-ai/DeepSeek-V4.1-Flash` | chat | — | — |
| Qwen3.5 397B A17B | `Qwen/Qwen3.5-397B-A17B` | chat | — | — |

## Quick start

### curl

```bash
export MODELSCOPE_API_KEY="your-key"
curl https://api-inference.modelscope.cn/v1/chat/completions \
  -H "Authorization: Bearer $MODELSCOPE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "ZhipuAI/GLM-4.7-Flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api-inference.modelscope.cn/v1", api_key=os.environ["MODELSCOPE_API_KEY"])
reply = client.chat.completions.create(
    model="ZhipuAI/GLM-4.7-Flash",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Free models added | — |
| 2026-08-19 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20ModelScope%20%28https%3A%2F%2Fmodelscope.cn%29.%20Base%20URL%3A%20https%3A%2F%2Fapi-inference.modelscope.cn%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Concurrency%20limited%20dynamically%20according%20to%20platform%20load%3B%20Counted%20in%20Magicubes%3A%20about%200.5%2C%201%20or%202%20per%20call%20depending%20on%20model%20size%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
