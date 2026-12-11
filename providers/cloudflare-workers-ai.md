**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Cloudflare Workers AI

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-16-D97757?style=flat-square)

> 10,000 neurons/day

Run open models on Cloudflare's global network. Workers AI includes 10,000 free neurons per day on every account (free and paid plans), no credit card required, shared across its catalog: DeepSeek V4.1 Flash, Qwen3.8 27B, GLM-5.3 Flash, Kimi K2.6, GPT-OSS, Gemma 4, Llama and more. Requests need your account ID in the URL.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | Varies by model |
| Daily / monthly limit | 10,000 neurons/day |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` |
| Native base URL | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/` |
| Anthropic-compatible URL | — |
| Extra setup | Cloudflare account ID (put in the base URL) |
| Website | [https://dash.cloudflare.com/](https://dash.cloudflare.com/) |
| Get an API key | [https://dash.cloudflare.com/](https://dash.cloudflare.com/) |
| Last verified | 2026-12-10 |

## Free models (16)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| FLUX.2 Dev (image) | `@cf/black-forest-labs/flux-2-dev` | image | — | — |
| Whisper Large v3 Turbo | `@cf/openai/whisper-large-v3-turbo` | transcription | — | — |
| EuroLLM 9B | `@cf/utter-project/eurollm-9b-it` | chat | 32K | — |
| Apertus v1.5 8B | `@cf/swiss-ai/apertus-v1.5-8b` | chat | 262K | — |
| Granite 4.0 H Micro | `@cf/ibm-granite/granite-4.0-h-micro` | chat | 131K | — |
| Gemma SEA-LION v4 27B | `@cf/aisingapore/gemma-sea-lion-v4-27b-it` | chat | 128K | — |
| Qwen2.5 Coder 32B | `@cf/qwen/qwen2.5-coder-32b-instruct` | chat | 32K | — |
| Llama 3.2 11B Vision | `@cf/meta/llama-3.2-11b-vision-instruct` | chat | 128K | ✅ |
| Llama 3.3 70B Instruct (fp8 fast) | `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | chat | 24K | — |
| Qwen3.8 27B | `@cf/qwen/qwen3.8-27b` | chat | 262K | — |
| GLM 4.7 Flash | `@cf/zai-org/glm-4.7-flash` | chat | 131K | — |
| Mistral Small 3.1 24B | `@cf/mistralai/mistral-small-3.1-24b-instruct` | chat | 128K | — |
| Gemma 4 26B A4B | `@cf/google/gemma-4-26b-a4b-it` | chat | 256K | — |
| Llama 4 Scout 17B | `@cf/meta/llama-4-scout-17b-16e-instruct` | chat | 131K | ✅ |
| GPT OSS 20B | `@cf/openai/gpt-oss-20b` | chat | 128K | — |
| GPT OSS 120B | `@cf/openai/gpt-oss-120b` | chat | 128K | — |

## Quick start

### curl

```bash
export CLOUDFLARE_WORKERS_AI_API_KEY="your-key"
curl https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1/chat/completions \
  -H "Authorization: Bearer $CLOUDFLARE_WORKERS_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "@cf/openai/gpt-oss-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1", api_key=os.environ["CLOUDFLARE_WORKERS_AI_API_KEY"])
reply = client.chat.completions.create(
    model="@cf/openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-04 | Models no longer free | Cloudflare retired this model on November 20, 2026 (requests now fail with HTTP 410 "Model has been deprecated"). |
| 2026-11-18 | Models no longer free | Cloudflare's Workers AI pricing page now lists it among the models that require a paid billing method, so it is no longer usable on a free account without a… |
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Models no longer free | Cloudflare marks the model as unavailable (the -fp8 variant remains) (Oct 21 2026). |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Models no longer free | Deprecated by Cloudflare on 2025-10-01 (Workers AI changelog). |
| 2026-10-04 | Free models added | — |

## Verification notes

Confirmed 2026-12-10: Workers Free plan includes 10,000 Neurons/day. Several models were retired/moved to paid (see Free Tier Changes sheet).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Cloudflare%20Workers%20AI%20%28https%3A%2F%2Fdash.cloudflare.com%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.cloudflare.com%2Fclient%2Fv4%2Faccounts%2F%7Baccount_id%7D%2Fai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Varies%20by%20model%3B%2010%2C000%20neurons%2Fday%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
