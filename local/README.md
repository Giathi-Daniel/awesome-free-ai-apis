**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

# 💻 Local & self-hosted: unlimited and private (10 tools)

No rate limits, no sign-up, nothing leaves your computer. Your hardware is the only limit. Every tool below exposes an
**OpenAI-compatible** server on `localhost`, so any code from this repo works by changing the base URL.

| Tool | Type | Highlights | Local base URL | OpenAI API | Needs |
|---|---|---|---|---|---|
| [Ollama](https://ollama.com/) | CLI + API | 100+ models, GPU acceleration, OpenAI-compatible endpoint | `http://localhost:11434 (OpenAI-compatible at /v1)` | Yes | No account / no card |
| [LM Studio](https://lmstudio.ai/) | Desktop GUI | Any GGUF model, built-in model browser, offline | `http://localhost:1234` | Yes | No account / no card |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | C/C++ engine | Runs any GGUF, minimal dependencies | `http://localhost:8080/v1` | Yes | No account / no card |
| [GPT4All](https://gpt4all.io/) | Desktop app | CPU-only, no GPU required, open source (no release since Feb 2025) | `http://localhost:4891/v1` | Yes | No account / no card |
| [Jan.ai](https://jan.ai/) | Desktop app | Privacy-focused, 100% offline ChatGPT alternative | `http://localhost:1337/v1` | Yes | No account / no card |
| [Off Grid AI Desktop](https://github.com/off-grid-ai/OGAD) | Desktop app | Chat, image generation and file search on local GGUF models, OpenAI-compatible local… | `http://localhost (see app settings)` | Yes | No account / no card |
| [KoboldCpp](https://github.com/LostRuins/koboldcpp) | Single executable | Optimized for creative writing, GGUF | `http://localhost:5001/api/v1` | Yes | No account / no card |
| [llamafile](https://github.com/mozilla-ai/llamafile) | Single executable | Multi-platform, combines llama.cpp + Cosmopolitan Libc | `http://localhost:8080/v1` | Yes | No account / no card |
| [Text Generation WebUI](https://github.com/oobabooga/textgen) | Gradio UI | Highly customizable, advanced local experimentation | `http://localhost:5000/v1` | Yes | No account / no card |
| [BentoML](https://github.com/bentoml/BentoML) | Inference platform | Deploy any AI/ML model anywhere, production-grade | `http://localhost:3000` | No (custom serving API) | No account / no card |

## Popular models to pull

| Tool | Models listed |
|---|---|
| GPT4All | `GPT4All-13B-Snoozy.ggmlv3.q4_0`, `Meta-Llama-3-8B-Instruct.Q4_0.gguf`, `nomic-embed-text-v1.5.f16.gguf` |
| Jan.ai | `gpt-oss-20b`, `lfm3-1.7b`, `flint-40b`, `prism-ml/Ternary-Bonsai-2-27B-gguf`, `gemma-4-12b-it`, `unsloth/Qwen3.8-27B-GGUF`, `llama3-8b-instruct`, `mistral-7b-instruct`, `gemma-2-9b-it` |
| KoboldCpp | `koboldcpp/gguf` |
| llama.cpp | `gguf-model` |
| llamafile | `llava-1.5-7b-q4`, `mistral-7b-instruct-v0.2.Q4_K_M`, `tinyllama-1.1b-chat-v1.0.Q8_0` |
| LM Studio | `gpt-oss-20b`, `lfm3-1.7b`, `flint-40b`, `prism-ml/Ternary-Bonsai-2-27B-gguf`, `gemma-4-12b-it`, `unsloth/Qwen3.8-27B-GGUF`, `llama-3.1-8b-instruct`, `gemma-2-9b-it`, `mistral-nemo-instruct`, `Phi-3-mini-4k-instruct` |
| Ollama | `gemma4`, `gpt-oss:20b`, `gpt-oss:120b`, `nemotron-3.5-super:120b`, `flint:40b`, `nemotron-3.5-bolt:e4b`, `lfm3:1.7b`, `mimo-v2.6:9b`, `ministral-3:8b`, `bonsai-2:9b`, `qwen3.6:35b`, `qwen3.8:27b`, `gemma4:12b`, `llama3.2:3b`, `gemma2:9b`, `mistral-nemo:12b`, `phi3.5:mini`, `deepseek-coder-v2` |
| Text Generation WebUI | `local-model` |

## 60-second start with Ollama

```bash
# macOS / Linux / Windows: https://ollama.com/download
ollama pull gpt-oss:20b
curl http://localhost:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-oss:20b", "messages": [{"role": "user", "content": "hello"}]}'
```

**Claude Code, fully offline:** Ollama and LM Studio both serve an Anthropic-compatible endpoint, so
`ANTHROPIC_BASE_URL=http://localhost:11434 ANTHROPIC_AUTH_TOKEN=ollama ANTHROPIC_MODEL=gpt-oss:20b claude` works. Details in
[Claude Code with free models](../guides/claude-code-with-free-models.md#option-c-fully-local-and-offline).

**How much hardware?** Rough rule: a 4-bit model needs about **0.6 GB of (V)RAM per billion parameters**. 8B ≈ 5 GB, 20B ≈ 12-14 GB, 70B ≈ 40 GB+.


---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
