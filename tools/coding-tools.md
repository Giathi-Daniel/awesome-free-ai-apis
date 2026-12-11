**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# 🛠️ Use free models in your tools (19)

Almost every tool takes the same three things: **base URL**, **API key**, **model ID**. All three are on each [provider page](../providers/README.md).

## Coding assistant

### [Claude Code](https://code.claude.com/docs/en/overview) · CLI

Needs the Anthropic Messages API (/v1/messages), not OpenAI Chat Completions. Use a provider with a native Anthropic endpoint (OpenRouter, Z.AI, FreeInference, local Ollama, LM Studio) or put a translation proxy (LiteLLM, claude-code-router) in front of an OpenAI-only provider. Always set ANTHROPIC_MODEL.

```text
export ANTHROPIC_BASE_URL=<anthropic-compatible URL>; export ANTHROPIC_AUTH_TOKEN=<key>; export ANTHROPIC_MODEL=<model id>  (e.g. Z.AI: https://api.z.ai/api/anthropic + glm-4.7-flash)
```

### [Codex CLI](https://github.com/openai/codex) · CLI

Add a provider block to ~/.codex/config.toml with wire_api = "chat".

```text
~/.codex/config.toml
```

### [Cursor](https://cursor.com) · IDE

Settings > Models > enable "Override OpenAI Base URL", paste the provider base URL + key, then Add model with the model ID (e.g. Groq https://api.groq.com/openai/v1 + openai/gpt-oss-120b). Only one custom base URL active at a time; tab-completion still uses Cursor models.

```text
Settings > Models
```

### [OpenCode](https://opencode.ai) · CLI

Use /connect or a per-provider environment variable (e.g. GROQ_API_KEY, GOOGLE_API_KEY).

```text
/connect or env vars
```

## Framework / app

### [LangChain (Python)](https://docs.langchain.com/oss/python/langchain/overview) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install langchain-openai
```

### [LangChain.js](https://docs.langchain.com/oss/javascript/langchain/overview) · JavaScript / TypeScript

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
npm install @langchain/openai
```

### [LlamaIndex](https://www.llamaindex.ai) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install llama-index-llms-openai-like
```

### [CrewAI](https://www.crewai.com) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install crewai
```

### [Pydantic AI](https://pydantic.dev/docs/ai/overview/) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install pydantic-ai
```

### [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install openai-agents
```

### [Vercel AI SDK](https://ai-sdk.dev) · JavaScript / TypeScript

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
npm install ai @ai-sdk/openai-compatible
```

### [LiteLLM](https://www.litellm.ai) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install litellm
```

### [Agno](https://www.agno.com) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install agno openai
```

### [smolagents (Hugging Face)](https://huggingface.co/docs/smolagents) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install smolagents openai
```

### [DSPy](https://dspy.ai/current/) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install dspy
```

### [Google ADK](https://adk.dev/) · Python

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
pip install google-adk litellm
```

### [n8n](https://n8n.io) · No-code

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
settings only
```

### [Dify](https://dify.ai) · No-code

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
settings only
```

### [Open WebUI](https://openwebui.com) · No-code

Point the OpenAI-compatible client at any free provider base URL with its key and a free model ID.

```text
settings only
```


---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
