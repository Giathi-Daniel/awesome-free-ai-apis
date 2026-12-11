**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Google AI Studio

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-8-D97757?style=flat-square)

> Varies by model (shown in AI Studio). Free: Gemini 4 Hydrogen, Gemini 3.x Flash / Flash-Lite and Gemma 4; Gemini 3.x Pro and the other Gemini 4 models are paid

Google AI Studio is Google's free prototyping console and API for Gemini models. The free tier covers the current Flash family (Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite), Gemini 3 Flash Preview and the Gemini 2.5 models; the newest Pro models (Gemini 3.1 Pro and later) are paid only. Google no longer publishes the free per-model rate limits in its docs: they are shown in AI Studio. Gemini 2.5 models are kept for existing users and Google recommends 3.5 Flash-Lite or 3.8 Flash for new projects. Free-tier prompts may be used to improve Google products.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | Varies by model (per-model limits are now shown only inside AI Studio) |
| Daily / monthly limit | Varies by model (shown in AI Studio). Free: Gemini 4 Hydrogen, Gemini 3.x Flash / Flash-Lite and Gemma 4; Gemini 3.x Pro and the other Gemini 4 models are paid |
| Sign-up | Free account, no card |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://generativelanguage.googleapis.com/v1beta/openai` |
| Native base URL | `https://generativelanguage.googleapis.com/v1beta` |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://aistudio.google.com/](https://aistudio.google.com/) |
| Get an API key | [https://aistudio.google.com/](https://aistudio.google.com/) |
| Last verified | 2026-12-10 |

## Free models (8)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Gemini 3.8 Flash | `gemini-3.8-flash` | chat | 1M | ✅ |
| Gemma 4 26B A4B IT | `gemma-4-26b-a4b-it` | chat | 256K | — |
| Gemma 4 31B IT | `gemma-4-31b-it` | chat | 256K | — |
| Gemini 3 Flash Preview | `gemini-3-flash-preview` | chat | 1M | ✅ |
| Gemini 3.1 Flash-Lite | `gemini-3.1-flash-lite` | chat | 1M | ✅ |
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` | chat | 1M | ✅ |
| Gemini 3.6 Flash | `gemini-3.6-flash` | chat | 1M | ✅ |
| Gemini 4 Hydrogen | `gemini-4-hydrogen` | chat | — | ✅ |

## Quick start

### curl

```bash
export GOOGLE_AI_STUDIO_API_KEY="your-key"
curl https://generativelanguage.googleapis.com/v1beta/openai/chat/completions \
  -H "Authorization: Bearer $GOOGLE_AI_STUDIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "gemma-4-31b-it", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://generativelanguage.googleapis.com/v1beta/openai", api_key=os.environ["GOOGLE_AI_STUDIO_API_KEY"])
reply = client.chat.completions.create(
    model="gemma-4-31b-it",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-23 | Models no longer free | Google answers "no longer available to new users" (404) and points to Gemini 3.5 Flash-Lite. |
| 2026-11-21 | Models no longer free | — |
| 2026-11-18 | Free models added | — |
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Models no longer free | Deprecated: now routed automatically to gemini-3.6-flash and no longer selectable (ai.google.dev deprecations). |
| 2026-10-04 | Models no longer free | Model ID no longer listed in the Gemini API pricing/deprecations pages; superseded by Gemini 3.5–3.8. |
| 2026-10-04 | Free models added | — |

## Verification notes

Free tier confirmed 2026-12-10 on the Gemini API pricing page (free input & output tokens on supported models). Newest premium models (e.g. Gemini 4 Carbon, Gemini 4 Neon) are stated as NOT available on the free tier; per-model quotas shown only in AI Studio.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Google%20AI%20Studio%20%28https%3A%2F%2Faistudio.google.com%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fgenerativelanguage.googleapis.com%2Fv1beta%2Fopenai.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Varies%20by%20model%20%28per-model%20limits%20are%20now%20shown%20only%20inside%20AI%20Studio%29%3B%20Varies%20by%20model%20%28shown%20in%20AI%20Studio%29.%20Free%3A%20Gemini%204%20Hydrogen%2C%20Gemini%203.x%20Flash%20%2F%20Flash-Lite%20and%20Gemma%204%3B%20Gemini%203.x%20Pro%20and%20the%20other%20Gemini%204%20models%20are%20paid%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
