**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Google Vertex AI express mode (Gemini Enterprise Agent Platform)

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> Free-tier quota access, no billing account; Duration: Up to 90 days for new Google Cloud users

Express mode gives new Google Cloud users an API key for Vertex AI Gemini models, with "no billing information" needed, for up to 90 days within free-tier quotas. Billing can be added later to raise quotas. It uses the global endpoint, with no project ID or location.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | Free-tier quota access, no billing account; Duration: Up to 90 days for new Google Cloud users |
| Rate limit | Gemini 2.5 models: 10 RPM; Gemini 3 models: dynamic limits |
| Daily / monthly limit | Free-tier quotas (per model) |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | — |
| Native base URL | `https://aiplatform.googleapis.com/v1/publishers/google/models/MODEL_ID:generateContent` |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview) |
| Get an API key | [https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview) |
| Last verified | 2026-12-10 |

## Free models (5)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Gemini 3.1 Pro Preview | `gemini-3.1-pro-preview` | chat | 1M | ✅ |
| Gemini 3 Flash Preview | `gemini-3-flash-preview` | chat | 1M | ✅ |
| Gemini 2.5 Pro | `gemini-2.5-pro` | chat | 1M | ✅ |
| Gemini 2.5 Flash | `gemini-2.5-flash` | chat | 1M | ✅ |
| Gemini 2.5 Flash-Lite | `gemini-2.5-flash-lite` | chat | 1M | ✅ |

## Quick start

This provider uses its own (non-OpenAI) API at `https://aiplatform.googleapis.com/v1/publishers/google/models/MODEL_ID:generateContent`. See the [official docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview) for the request format, or put [LiteLLM](https://docs.litellm.ai) in front of it to get an OpenAI-compatible endpoint.

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Google%20Vertex%20AI%20express%20mode%20%28Gemini%20Enterprise%20Agent%20Platform%29%20%28https%3A%2F%2Fdocs.cloud.google.com%2Fgemini-enterprise-agent-platform%2Fmodels%2Fstart%2Fexpress-mode%2Foverview%29.%20Base%20URL%3A%20see%20docs.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Gemini%202.5%20models%3A%2010%20RPM%3B%20Gemini%203%20models%3A%20dynamic%20limits%3B%20Free-tier%20quotas%20%28per%20model%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
