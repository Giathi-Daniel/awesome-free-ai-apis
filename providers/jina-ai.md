**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Jina AI (Embeddings / Reader API)

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> Free tokens on an auto-generated key (amount not stated on page); Duration: Keys do not expire

Jina's search foundation APIs (embeddings, reranker, Reader) give every new visitor an auto-generated API key with free tokens usable on any Jina model. NOTE: these are embedding, rerank and reader models, not chat LLMs. (Details partly based on third-party sources; check the provider's own page before relying on it.)

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | Free tokens on an auto-generated key (amount not stated on page); Duration: Keys do not expire |
| Rate limit | Free key: 100 RPM, 100K TPM (embeddings); IP limit 10,000 req/60s |
| Daily / monthly limit | Token-based |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.jina.ai/v1` |
| Native base URL | `https://api.jina.ai/v1/embeddings` |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://jina.ai/embeddings/](https://jina.ai/embeddings/) |
| Get an API key | [https://jina.ai/embeddings/](https://jina.ai/embeddings/) |
| Last verified | 2026-12-10 |

## Free models (5)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Jina Embeddings v5 Text Small | `jina-embeddings-v5-text-small` | embedding | — | — |
| Jina Embeddings v5 Text Nano | `jina-embeddings-v5-text-nano` | embedding | — | — |
| Jina Embeddings v5 Omni Small | `jina-embeddings-v5-omni-small` | embedding | — | ✅ |
| Jina Embeddings v3 | `jina-embeddings-v3` | embedding | 8K | — |
| Jina ColBERT v2 | `jina-colbert-v2` | chat | 8K | — |

## Quick start

### curl

```bash
export JINA_AI_API_KEY="your-key"
curl https://api.jina.ai/v1/chat/completions \
  -H "Authorization: Bearer $JINA_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "jina-colbert-v2", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.jina.ai/v1", api_key=os.environ["JINA_AI_API_KEY"])
reply = client.chat.completions.create(
    model="jina-colbert-v2",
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

## Verification notes

Model-list check: Public model list: 5 of 5 listed models not found (jina-embeddings-v5-text-small, jina-embeddings-v5-text-nano, jina-embeddings-v5-omni-small).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Jina%20AI%20%28Embeddings%20%2F%20Reader%20API%29%20%28https%3A%2F%2Fjina.ai%2Fembeddings%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.jina.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Free%20key%3A%20100%20RPM%2C%20100K%20TPM%20%28embeddings%29%3B%20IP%20limit%2010%2C000%20req%2F60s%3B%20Token-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
