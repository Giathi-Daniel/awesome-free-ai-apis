**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# LLMTR

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-9-D97757?style=flat-square)

> Per-model daily allowance (e.g. 200K tokens/day on dated previews)

A Turkish OpenAI-compatible gateway whose terms say free chat models "can be called on a new account with zero balance before any top-up". Paid use is prepaid, with an 8% margin taken at top-up. The keyless /v1/models catalog shows these models at $0. (Details partly based on third-party sources; check the provider's own page before relying on it.)

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | Not published; lower allowance in an account's first 24h |
| Daily / monthly limit | Per-model daily allowance (e.g. 200K tokens/day on dated previews) |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://llmtr.com/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://llmtr.com/en/terms](https://llmtr.com/en/terms) |
| Get an API key | [https://llmtr.com/en/terms](https://llmtr.com/en/terms) |
| Last verified | 2026-12-10 |

## Free models (9)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Nemotron 3 Ultra 550B | `nvidia/nemotron-3-ultra-550b-a55b` | chat | 1M | — |
| Nemotron 3.5 Super VL (free) | `nvidia/nemotron-3.5-super-vl-free` | chat | 1M | ✅ |
| Qwen3.8 27B (free) | `qwen/qwen3.8-27b-free` | chat | 131K | — |
| GPT-OSS Safeguard 20B | `openai/gpt-oss-safeguard-20b` | moderation | 131K | — |
| DeepSeek V4.1 Flash | `evren/deepseek-v4.1-flash-tr` | chat | 1.1M | — |
| GLM-5.3 | `evren/glm-5.3-fp8` | chat | 512K | — |
| Gemma 4 31B | `evren/gemma-4-31b` | chat | 256K | — |
| Qwen3.8 Flash Next | `evren/qwen3.8-flash-next` | chat | 256K | — |
| K-EXAONE 2.5 | `lgai/k-exaone-2.5` | chat | 524K | — |

## Quick start

### curl

```bash
export LLMTR_API_KEY="your-key"
curl https://llmtr.com/v1/chat/completions \
  -H "Authorization: Bearer $LLMTR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "evren/deepseek-v4.1-flash-tr", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://llmtr.com/v1", api_key=os.environ["LLMTR_API_KEY"])
reply = client.chat.completions.create(
    model="evren/deepseek-v4.1-flash-tr",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-28 | Models no longer free | No longer listed in LLMTR's public model catalog. |
| 2026-11-18 | Models no longer free | No longer listed (checked against LLMTR's own model catalog). |
| 2026-11-18 | Free models added | — |
| 2026-11-04 | New free provider | — |

## Verification notes

Model-list check: Public model list: 1 of 9 listed models not found (lgai/k-exaone-2.5).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20LLMTR%20%28https%3A%2F%2Fllmtr.com%2Fen%2Fterms%29.%20Base%20URL%3A%20https%3A%2F%2Fllmtr.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%3B%20lower%20allowance%20in%20an%20account%27s%20first%2024h%3B%20Per-model%20daily%20allowance%20%28e.g.%20200K%20tokens%2Fday%20on%20dated%20previews%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
