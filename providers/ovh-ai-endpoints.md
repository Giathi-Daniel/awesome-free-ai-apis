**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# OVH AI Endpoints

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-26-D97757?style=flat-square)

> Unspecified

OVHcloud's AI Endpoints in Beta. Access open source models hosted in Europe including Qwen3Guard, Audio, and Image generation models.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | 2 RPM per IP per model (anonymous, free); 400 RPM with a key (pay-as-you-go) |
| Daily / monthly limit | Unspecified |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://endpoints.ai.cloud.ovh.net/](https://endpoints.ai.cloud.ovh.net/) |
| Get an API key | [https://endpoints.ai.cloud.ovh.net/](https://endpoints.ai.cloud.ovh.net/) |
| Last verified | 2026-12-10 |

## Free models (26)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GPT OSS 120B | `gpt-oss-120b` | chat | 128K | — |
| BGE-M3 (embeddings) | `bge-m3` | embedding | 8K | — |
| Whisper Large v3 Turbo | `whisper-large-v3-turbo` | transcription | — | — |
| Qwen2.5 VL 72B Instruct | `Qwen2.5-VL-72B-Instruct` | chat | 32K | ✅ |
| Mistral Small 3.2 24B | `Mistral-Small-3.2-24B-Instruct-2506` | chat | 128K | — |
| Llama 3.3 70B Instruct | `Meta-Llama-3_3-70B-Instruct` | chat | 128K | — |
| GPT OSS 20B | `gpt-oss-20b` | chat | 128K | — |
| Qwen3.5 9B | `Qwen3.5-9B` | chat | — | — |
| Qwen3.5 397B A17B | `Qwen3.5-397B-A17B` | chat | — | — |
| Qwen3.6 27B | `Qwen3.6-27B` | chat | — | — |
| Qwen3.8 27B | `Qwen3.8-27B` | chat | — | — |
| Qwen3Guard-Gen-0.6B (Beta) | `Qwen3Guard-Gen-0.6B` | moderation | 32K | — |
| Qwen3Guard-Gen-8B (Beta) | `Qwen3Guard-Gen-8B` | moderation | 32K | — |
| stable-diffusion-xl-base-v10 | `stable-diffusion-xl-base-v10` | image | — | — |
| nvr-tts-es-es | `nvr-tts-es-es` | speech | — | — |
| nvr-tts-de-de | `nvr-tts-de-de` | speech | — | — |
| nvr-tts-en-us | `nvr-tts-en-us` | speech | — | — |
| nvr-tts-it-it | `nvr-tts-it-it` | speech | — | — |
| DeepSeek V4.1 Flash 1017 | `DeepSeek-V4.1-Flash-1017` | chat | 1.1M | — |
| Qwen3.6 35B A3B | `qwen3.6-35b-a3b` | chat | 262K | — |
| Gemma 4 26B A4B | `gemma-4-26b-a4b` | chat | 262K | — |
| Qwen3 VL 30B A3B | `qwen3-vl-30b-a3b` | chat | 33K | ✅ |
| Nemotron 3 Nano 30B | `nemotron3-nano-30b` | chat | 262K | — |
| Nemotron 3 Nano Omni 30B | `nemotron3-omni-30b` | chat | 131K | ✅ |
| Laguna XS 2.1 | `laguna-xs-2.1` | chat | 131K | — |
| Solaria 3 | `solaria-3` | chat | — | — |

## Quick start

### curl

```bash
export OVH_AI_ENDPOINTS_API_KEY="your-key"
curl https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/chat/completions \
  -H "Authorization: Bearer $OVH_AI_ENDPOINTS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://oai.endpoints.kepler.ai.cloud.ovh.net/v1", api_key=os.environ["OVH_AI_ENDPOINTS_API_KEY"])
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
| 2026-11-18 | Free models added | — |
| 2026-11-04 | Free models added | — |
| 2026-10-04 | Free models added | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20OVH%20AI%20Endpoints%20%28https%3A%2F%2Fendpoints.ai.cloud.ovh.net%2F%29.%20Base%20URL%3A%20https%3A%2F%2Foai.endpoints.kepler.ai.cloud.ovh.net%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%282%20RPM%20per%20IP%20per%20model%20%28anonymous%2C%20free%29%3B%20400%20RPM%20with%20a%20key%20%28pay-as-you-go%29%3B%20Unspecified%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
