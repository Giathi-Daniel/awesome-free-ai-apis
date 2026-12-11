<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**
<!-- /nav -->

# 🧭 Choosing a free provider

There is no single "best" free API. Answer four questions and you'll land on 2-3 providers. **Always pick at least two**, so you can fail over when one rate-limits you.

```mermaid
flowchart TD
    A[What do you need?] --> B{Can you add a card<br/>or verify a phone?}
    B -->|No| C[No-card providers<br/>Google AI Studio · Groq · OpenRouter · Cohere · Z.AI]
    B -->|Yes| D[Also unlocks NVIDIA NIM · ModelScope<br/>SiliconFlow · Cerebras trial · Hyperbolic]
    A --> E{What matters most?}
    E -->|Speed| F[Groq · Cerebras · Inception Labs]
    E -->|Long context / images| G[Google AI Studio · Nemotron on Kilo/OpenRouter]
    E -->|Many models, one key| H[OpenRouter · Kilo · AIHubMix · Requesty]
    E -->|Privacy / EU| I[OVH AI Endpoints · Munito · Regolo · local Ollama]
    E -->|Claude Code| J[Z.AI · FreeInference · OpenRouter<br/>Anthropic-compatible list]
    E -->|Unlimited| K[Local: Ollama · LM Studio · llama.cpp]
```

## By use case

| Use case | First choice | Backup | Why |
|---|---|---|---|
| Chatbot / prototype | [Google AI Studio](../providers/google-ai-studio.md) | [Groq](../providers/groq.md) | Strong Gemini Flash models, generous limits, no card |
| Real-time / voice apps | [Groq](../providers/groq.md) | [Cerebras](../providers/cerebras.md) (trial) | Fastest tokens per second; Whisper for speech-to-text |
| Coding agent | [Z.AI](../providers/z-ai.md) (GLM-4.7-Flash) | [NVIDIA NIM](../providers/nvidia-nim.md) · [OpenRouter](../providers/openrouter.md) | Good tool calling, Anthropic endpoint for Claude Code |
| Try many models | [OpenRouter](../providers/openrouter.md) | [Kilo AI Gateway](../providers/kilo-ai-gateway.md) | Dozens of `:free` models behind one key |
| RAG / embeddings | [Voyage AI](../providers/voyage-ai.md) (200M free tokens) | [Jina AI](../providers/jina-ai.md) · [Cloudflare](../providers/cloudflare-workers-ai.md) | See [embedding models](../models/embeddings.md) |
| Image generation | [Cloudflare Workers AI](../providers/cloudflare-workers-ai.md) (FLUX.2) | [Pollinations](../providers/pollinations-ai.md) · [NovAI](../providers/novai.md) | See [image & video models](../models/image-and-video.md) |
| Southeast Asian languages | [SEA-LION API](../providers/sea-lion-api.md) | [Cloudflare](../providers/cloudflare-workers-ai.md) (SEA-LION v4) | Tuned for SEA languages |
| Thai | [OpenTyphoon](../providers/opentyphoon.md) | — | Thai-English Typhoon models |
| Indian languages | [Sarvam AI](../providers/sarvam-ai.md) (trial) | — | Indic chat, speech and translation |
| Korean | [KRAFTON Raon](../providers/krafton-raon.md) | — | Raon-1 mini, free for a limited time |
| EU data residency | [OVH AI Endpoints](../providers/ovh-ai-endpoints.md) | [Munito](../providers/munito.md) · [Regolo](../providers/regolo-ai.md) | EU-hosted; Munito and Regolo keep zero data |
| Private data / offline | [Ollama](../local/README.md) | LM Studio | Nothing leaves your machine |

## Read the fine print

| Check | Why it matters |
|---|---|
| **Rate limit (RPM)** | Agents and loops burn through 20-30 requests/minute fast. |
| **Daily cap (RPD / tokens per day)** | 50 requests/day is a demo, 1,000+/day is a side project. |
| **Card / phone** | 💳 usually means a $0 authorisation; 📱 can need a local (e.g. Chinese) number. |
| **Data use** | Some free tiers train on or log your prompts. See [Privacy & commercial use](privacy-and-commercial-use.md). |
| **Commercial use** | Trial keys (e.g. Cohere) can be evaluation-only. |
| **Stability** | Gateways rotate their free models often. Check the [change log](../changelog/free-tier-changes.md). |

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
