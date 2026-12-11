**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Pollinations.ai

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> Free usage paid from Quest Pollen earned in the dashboard

Open-source generative AI platform for text, image and audio. Anonymous access was removed: you now need a free secret key from enter.pollinations.ai (no card). Free usage is paid from Quest Pollen earned in the dashboard; the OpenAI-compatible endpoint is https://gen.pollinations.ai/v1 with models such as GPT-OSS 20B, Mistral Large 3, Kimi K2.6, GLM-5.3 Flash and DeepSeek V4 Flash.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | API key required (anonymous access removed); no card |
| Daily / monthly limit | Free usage paid from Quest Pollen earned in the dashboard |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://gen.pollinations.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://pollinations.ai](https://pollinations.ai) |
| Get an API key | [https://pollinations.ai](https://pollinations.ai) |
| Last verified | 2026-12-10 |

## Free models (5)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GPT-OSS 20B | `openai/gpt-oss-20b` | chat | 131K | — |
| Mistral Large 3 | `mistralai/mistral-large-3` | chat | 256K | — |
| Kimi K2.6 | `moonshotai/kimi-k2.6` | chat | 262K | — |
| GLM 5.3 Flash | `z-ai/glm-5.3-flash` | chat | 1M | — |
| DeepSeek V4 Flash | `deepseek/deepseek-v4-flash` | chat | 1M | — |

## Quick start

### curl

```bash
export POLLINATIONS_AI_API_KEY="your-key"
curl https://gen.pollinations.ai/v1/chat/completions \
  -H "Authorization: Bearer $POLLINATIONS_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-oss-20b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://gen.pollinations.ai/v1", api_key=os.environ["POLLINATIONS_AI_API_KEY"])
reply = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-18 | Models no longer free | Alias removed from the catalog (checked against Pollinations.ai's own model catalog). |
| 2026-10-13 | Models no longer free | The 'mistral' alias now points to a paid-only model on Pollinations. |
| 2026-10-13 | Free models added | — |
| 2026-08-19 | New free provider | — |

## Verification notes

Homepage 2026-12-10 shows free credits / quest rewards for your first API key, consistent with the Pollen-based free usage described.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Pollinations.ai%20%28https%3A%2F%2Fpollinations.ai%29.%20Base%20URL%3A%20https%3A%2F%2Fgen.pollinations.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28API%20key%20required%20%28anonymous%20access%20removed%29%3B%20no%20card%3B%20Free%20usage%20paid%20from%20Quest%20Pollen%20earned%20in%20the%20dashboard%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
