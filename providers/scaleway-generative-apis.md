**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Scaleway Generative APIs

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-19-D97757?style=flat-square)

> 1M tokens (+60 min audio transcription), all serverless models; Duration: One-time

European cloud provider with managed, OpenAI-compatible Generative APIs hosted in France. Every account gets 1M free tokens (plus 60 minutes of audio transcription) across all serverless models, including GPT-OSS 120B, DeepSeek V4.1 Flash, GLM-5.3, Gemma 4, Qwen3.8 and Mistral models. GDPR-friendly, data stays in the EU.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | 1M tokens (+60 min audio transcription), all serverless models; Duration: One-time |
| Rate limit | Organization quota in tokens/minute (see console) |
| Daily / monthly limit | Credit-based |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.scaleway.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://console.scaleway.com/generative-api/models](https://console.scaleway.com/generative-api/models) |
| Get an API key | [https://console.scaleway.com/generative-api/models](https://console.scaleway.com/generative-api/models) |
| Last verified | 2026-12-10 |

## Free models (19)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GPT-OSS 120B | `gpt-oss-120b` | chat | 128K | — |
| Whisper Large v3 | `whisper-large-v3` | transcription | — | — |
| Voxtral Small 24B | `voxtral-small-24b-2507` | chat | 32K | — |
| Holo2 30B A3B | `holo2-30b-a3b` | chat | 22K | — |
| Pixtral 12B | `pixtral-12b-2409` | chat | 128K | ✅ |
| Gemma 3 27B IT | `gemma-3-27b-it` | chat | 40K | ✅ |
| Qwen3 Coder 30B A3B | `qwen3-coder-30b-a3b-instruct` | chat | 128K | — |
| Devstral 2 123B | `devstral-2-123b-instruct-2512` | chat | 200K | — |
| DeepSeek V4.1 Flash (1017) | `deepseek-v4.1-flash-1017` | chat | 256K | — |
| Qwen3 235B A22B Instruct 2507 | `qwen3-235b-a22b-instruct-2507` | chat | 250K | — |
| GLM 5.3 | `glm-5.3` | chat | 256K | — |
| Gemma 4 26B A4B IT | `gemma-4-26b-a4b-it` | chat | 256K | — |
| Qwen3.6 35B A3B | `qwen3.6-35b-a3b` | chat | 256K | — |
| DeepSeek V4 Flash (0731) | `deepseek-v4-flash-0731` | chat | 256K | — |
| Mistral Medium 3.5 128B | `mistral-medium-3.5-128b` | chat | 128K | — |
| Mistral Small 3.2 24B | `mistral-small-3.2-24b-instruct-2506` | chat | 128K | — |
| Llama 3.3 70B Instruct | `llama-3.3-70b-instruct` | chat | 128K | — |
| Qwen3.5 397B A17B | `qwen3.5-397b-a17b` | chat | — | — |
| Qwen3.8 27B | `qwen3.8-27b` | chat | — | — |

## Quick start

### curl

```bash
export SCALEWAY_GENERATIVE_APIS_API_KEY="your-key"
curl https://api.scaleway.ai/v1/chat/completions \
  -H "Authorization: Bearer $SCALEWAY_GENERATIVE_APIS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.scaleway.ai/v1", api_key=os.environ["SCALEWAY_GENERATIVE_APIS_API_KEY"])
reply = client.chat.completions.create(
    model="gpt-oss-120b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | Models no longer free | Deprecated by Scaleway on Oct 16, 2026; end of life Nov 16, 2026, requests are routed to glm-5.3. |
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Free models added | — |
| 2026-10-04 | Models no longer free | Only Mistral Large 3 (2512) remains in the catalog and it is not available on serverless. |
| 2026-10-04 | Free models added | — |

## Verification notes

Console login page blocks automated access; free-token claim not re-verified.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Scaleway%20Generative%20APIs%20%28https%3A%2F%2Fconsole.scaleway.com%2Fgenerative-api%2Fmodels%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.scaleway.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Organization%20quota%20in%20tokens%2Fminute%20%28see%20console%29%3B%20Credit-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
