**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Groq

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> 1,000 requests/day and 200K tokens/day on gpt-oss / Qwen (varies by model)

GroqCloud runs open models on Groq's LPU chips, among the fastest inference available. The free Developer plan needs no card: GPT-OSS 120B/20B and Qwen3.8 27B get 30 requests/minute and 1,000 requests/day, plus Whisper for speech-to-text. Older Llama 3.x models and Compound were retired in August and September 2026.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | 30 RPM; 8K TPM on most chat models (varies by model) |
| Daily / monthly limit | 1,000 requests/day and 200K tokens/day on gpt-oss / Qwen (varies by model) |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.groq.com/openai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://console.groq.com/](https://console.groq.com/) |
| Get an API key | [https://console.groq.com/](https://console.groq.com/) |
| Last verified | 2026-12-10 |

## Free models (6)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GPT-OSS 120B | `openai/gpt-oss-120b` | chat | 131K | — |
| Qwen3.8 27B | `qwen/qwen3.8-27b` | chat | 131K | — |
| Whisper Large v3 | `whisper-large-v3` | transcription | — | — |
| Whisper Large v3 Turbo | `whisper-large-v3-turbo` | transcription | — | — |
| GPT-OSS 20B | `openai/gpt-oss-20b` | chat | 131K | — |
| GPT-OSS Safeguard 20B | `openai/gpt-oss-safeguard-20b` | moderation | 131K | — |

## Quick start

### curl

```bash
export GROQ_API_KEY="your-key"
curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-oss-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
reply = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-10-21 | Models no longer free | Groq now offers MiniMax M2.7 to Enterprise customers only (official model page, Oct 21 2026). |
| 2026-10-13 | Models no longer free | Deprecated by Groq (console.groq.com/docs/deprecations); not in the current model list. |
| 2026-10-04 | Models no longer free | Deprecated by Groq on September 14, 2026; replaced by Qwen3.8 27B. |
| 2026-10-04 | Free models added | — |
| 2026-08-19 | Models no longer free | Officially deprecated and shut down by Groq on 2026-08-16 (confirmed via console.groq.com/docs/deprecations). Replacements: openai/gpt-oss-20b and… |

## Verification notes

Rate-limits docs page loads and describes RPM/RPD/TPM/TPD limits, but the exact free-plan numbers are only visible in the console after login, so the 30 RPM / 1,000 RPD figures could not be independently confirmed.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Groq%20%28https%3A%2F%2Fconsole.groq.com%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.groq.com%2Fopenai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2830%20RPM%3B%208K%20TPM%20on%20most%20chat%20models%20%28varies%20by%20model%29%3B%201%2C000%20requests%2Fday%20and%20200K%20tokens%2Fday%20on%20gpt-oss%20%2F%20Qwen%20%28varies%20by%20model%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
