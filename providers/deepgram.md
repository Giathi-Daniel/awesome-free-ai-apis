**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Deepgram (speech) 🆕

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-6-D97757?style=flat-square)

> $200 free credit, no card, no expiration; Duration: One-time

Deepgram makes its own speech models: Flux and Nova-3 for speech-to-text and Aura-2 for text-to-speech. New accounts get $200 of credit with no card, and the credit does not expire. NOTE: speech and audio only, not chat.

> [!WARNING]
> - Not a chat LLM API: embeddings, reranking or retrieval only.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | $200 free credit, no card, no expiration; Duration: One-time |
| Rate limit | 150 concurrent streaming speech-to-text connections (Pay as you go) |
| Daily / monthly limit | Credit-based (about 43,000 minutes of Nova-3 transcription) |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.deepgram.com/v1` |
| Native base URL | `https://api.deepgram.com/v1/listen` |
| Anthropic-compatible URL | — |
| Extra setup | Native REST and WebSocket API (Authorization: Token <key>), not OpenAI-compatible. |
| Website | [https://deepgram.com/pricing](https://deepgram.com/pricing) |
| Get an API key | [https://console.deepgram.com/signup](https://console.deepgram.com/signup) |
| Last verified | 2026-12-11 |

## Free models (6)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Flux (English) | `flux-general-en` | transcription | — | — |
| Flux (Multilingual) | `flux-general-multi` | transcription | — | — |
| Nova-3 | `nova-3` | transcription | — | — |
| Nova-3 Medical | `nova-3-medical` | transcription | — | — |
| Whisper Large | `whisper-large` | transcription | — | — |
| Aura-2 (e.g. aura-2-thalia-en) | `aura-2-thalia-en` | speech | — | — |

## Quick start

This provider uses its own (non-OpenAI) API at `https://api.deepgram.com/v1`. See the [official docs](https://deepgram.com/pricing) for the request format, or put [LiteLLM](https://docs.litellm.ai) in front of it to get an OpenAI-compatible endpoint.

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-11 | New free provider | $200 free credit for speech-to-text and text-to-speech, no card, no expiration. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Deepgram%20%28speech%29%20%28https%3A%2F%2Fdeepgram.com%2Fpricing%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.deepgram.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28150%20concurrent%20streaming%20speech-to-text%20connections%20%28Pay%20as%20you%20go%29%3B%20Credit-based%20%28about%2043%2C000%20minutes%20of%20Nova-3%20transcription%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
