**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Voyage AI (embeddings & rerankers)

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> First 200M tokens free per model (voyage-4 family, rerank-2.5); 50M on domain models; Duration: One-time per account per model

Voyage AI gives each account the first 200M tokens free on each of its current embedding and reranking models (50M on finance/law/multilingual models), plus 150B pixels on multimodal. NOTE: embeddings and rerankers only, not chat. The free tokens do not apply to the Batch API.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | First 200M tokens free per model (voyage-4 family, rerank-2.5); 50M on domain models; Duration: One-time per account per model |
| Rate limit | Reduced until a payment method is added (Tier 1 = 2000 RPM, 2M-16M TPM) |
| Daily / monthly limit | Token-based |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.voyageai.com/v1` |
| Native base URL | `https://api.voyageai.com/v1/embeddings` |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://docs.voyageai.com/docs/pricing](https://docs.voyageai.com/docs/pricing) |
| Get an API key | [https://docs.voyageai.com/docs/pricing](https://docs.voyageai.com/docs/pricing) |
| Last verified | 2026-12-10 |

## Free models (6)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Voyage 4 Large | `voyage-4-large` | embedding | — | — |
| Voyage 4 | `voyage-4` | embedding | — | — |
| Voyage 4 Lite | `voyage-4-lite` | embedding | — | — |
| Voyage Code 3 | `voyage-code-3` | embedding | — | — |
| Rerank 2.5 | `rerank-2.5` | rerank | — | — |
| Voyage Multimodal 3.5 | `voyage-multimodal-3.5` | embedding | — | — |

## Quick start

### curl

```bash
export VOYAGE_AI_API_KEY="your-key"
curl https://api.voyageai.com/v1/chat/completions \
  -H "Authorization: Bearer $VOYAGE_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "MODEL_ID", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.voyageai.com/v1", api_key=os.environ["VOYAGE_AI_API_KEY"])
reply = client.chat.completions.create(
    model="MODEL_ID",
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

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Voyage%20AI%20%28embeddings%20%26%20rerankers%29%20%28https%3A%2F%2Fdocs.voyageai.com%2Fdocs%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.voyageai.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Reduced%20until%20a%20payment%20method%20is%20added%20%28Tier%201%20%3D%202000%20RPM%2C%202M-16M%20TPM%29%3B%20Token-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
