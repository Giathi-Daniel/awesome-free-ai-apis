**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# NVIDIA NIM

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-16-D97757?style=flat-square)

> No published credit amount: free, rate-limited trial endpoints for development; Duration: Trial access (no expiry published)

NVIDIA's API catalog (build.nvidia.com) offers free, rate-limited trial endpoints for dozens of models, including Nemotron 3.5, Nemotron 3 Ultra and DeepSeek V4.1 Flash, through an OpenAI-compatible API. Phone verification is required. Limits are around 40 requests/minute and are not officially published. NVIDIA retires endpoints often, so check the model page for a deprecation notice.

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | No published credit amount: free, rate-limited trial endpoints for development; Duration: Trial access (no expiry published) |
| Rate limit | ~40 RPM (varies per model, not published) |
| Daily / monthly limit | — |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://integrate.api.nvidia.com/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://build.nvidia.com/explore/discover](https://build.nvidia.com/explore/discover) |
| Get an API key | [https://build.nvidia.com/explore/discover](https://build.nvidia.com/explore/discover) |
| Last verified | 2026-12-10 |

## Free models (16)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GLM-5.3 Flash | `z-ai/glm-5.3-flash` | chat | 1M | — |
| Riva Translate 4B v2 | `nvidia/riva-translate-4b-instruct-v2` | chat | — | — |
| Cosmos Reason 2 8B | `nvidia/cosmos-reason2-8b` | chat | — | — |
| Muse Glimmer 30B | `meta/muse-glimmer-30b` | chat | — | — |
| Gemma 3 12B IT | `google/gemma-3-12b-it` | chat | 128K | ✅ |
| Nemotron 3.5 Bolt E4B (vision) | `nvidia/nemotron-3.5-bolt-e4b` | chat | 128K | ✅ |
| Nemotron 3 Nano Omni 30B (reasoning) | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | chat | 256K | ✅ |
| Gemma 4 31B IT | `google/gemma-4-31b-it` | chat | 262K | — |
| MiniMax M3.1 Flash | `minimaxai/minimax-m3.1-flash` | chat | 1M | — |
| Mistral Large 4 | `mistralai/mistral-large-4-1t-a52b` | chat | 1M | — |
| Step 5 Preview | `stepfun-ai/step-5-preview` | chat | 1M | — |
| Nemotron 3.5 Super VL | `nvidia/nemotron-3.5-super-vl-120b-a12b` | chat | 1M | ✅ |
| Nemotron 3 Ultra 550B A55B | `nvidia/nemotron-3-ultra-550b-a55b` | chat | 1M | — |
| Nemotron 3.5 Lightning 30B A3B | `nvidia/nemotron-3.5-lightning-30b-a3b` | chat | 1M | — |
| Kimi K3.1 Pro | `moonshotai/kimi-k3.1-pro` | chat | — | — |
| Laguna XS 2.1 | `poolside/laguna-xs-2.1` | chat | — | — |

## Quick start

### curl

```bash
export NVIDIA_NIM_API_KEY="your-key"
curl https://integrate.api.nvidia.com/v1/chat/completions \
  -H "Authorization: Bearer $NVIDIA_NIM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "google/gemma-4-31b-it", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=os.environ["NVIDIA_NIM_API_KEY"])
reply = client.chat.completions.create(
    model="google/gemma-4-31b-it",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-18 | Models no longer free | Endpoint retired by NVIDIA (checked against NVIDIA NIM's own model catalog). |
| 2026-11-18 | Free models added | — |
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Models no longer free | No longer supported after Jan 26, 2026 (build.nvidia.com deprecation notice). |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Models no longer free | — |
| 2026-10-04 | Free models added | — |

## Verification notes

build.nvidia.com confirms "Free serverless APIs for development" with Free Endpoint labels on model pages. ~40 RPM figure is not published by NVIDIA. Model-list check: Public model list: 2 of 16 listed models not found (google/gemma-4-31b-it, meta/muse-glimmer-30b).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20NVIDIA%20NIM%20%28https%3A%2F%2Fbuild.nvidia.com%2Fexplore%2Fdiscover%29.%20Base%20URL%3A%20https%3A%2F%2Fintegrate.api.nvidia.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28~40%20RPM%20%28varies%20per%20model%2C%20not%20published%29%3B%20%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
