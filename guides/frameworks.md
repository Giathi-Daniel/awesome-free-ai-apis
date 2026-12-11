<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**
<!-- /nav -->

# 🧱 Using free models in frameworks

Every framework below can talk to an **OpenAI-compatible** endpoint, so every provider in this repo works with it. The pattern is always the same: **base URL + API key + model ID**. The examples use [Groq](../providers/groq.md); swap in any provider from the [list](../providers/README.md).

## Python

### OpenAI SDK (the base for everything)

```python
from openai import OpenAI
client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
```

### LangChain

```python
from langchain_openai import ChatOpenAI  # pip install langchain-openai
llm = ChatOpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"], model="openai/gpt-oss-120b")
print(llm.invoke("hello").content)
```

### LlamaIndex

```python
from llama_index.llms.openai_like import OpenAILike  # pip install llama-index-llms-openai-like
llm = OpenAILike(api_base="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"],
                 model="openai/gpt-oss-120b", is_chat_model=True)
```

### Pydantic AI

```python
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

model = OpenAIChatModel("openai/gpt-oss-120b",
    provider=OpenAIProvider(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"]))
agent = Agent(model)
```

### CrewAI

```python
from crewai import LLM
llm = LLM(model="openai/openai/gpt-oss-120b", base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
```

<sub>CrewAI routes through LiteLLM: the first `openai/` tells it to use the OpenAI-compatible client, the rest is the provider's model ID.</sub>

### LiteLLM

```python
import litellm
r = litellm.completion(model="openai/openai/gpt-oss-120b", api_base="https://api.groq.com/openai/v1",
                       api_key=os.environ["GROQ_API_KEY"], messages=[{"role": "user", "content": "hi"}])
```

LiteLLM also has native prefixes for many providers (`groq/`, `gemini/`, `openrouter/`, `cerebras/`, `nvidia_nim/`…), and a proxy server with failover: see [Failover & rate limits](failover-and-rate-limits.md).

### OpenAI Agents SDK

```python
from agents import Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled
from openai import AsyncOpenAI

client = AsyncOpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
set_tracing_disabled(True)   # tracing uploads to OpenAI by default
agent = Agent(name="helper", model=OpenAIChatCompletionsModel(model="openai/gpt-oss-120b", openai_client=client))
print(Runner.run_sync(agent, "hello").final_output)
```

### smolagents · DSPy · Agno · Google ADK

```python
# smolagents
from smolagents import OpenAIServerModel
model = OpenAIServerModel(model_id="openai/gpt-oss-120b", api_base="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])

# DSPy
import dspy
dspy.configure(lm=dspy.LM("openai/openai/gpt-oss-120b", api_base="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"]))

# Agno
from agno.models.openai.like import OpenAILike
model = OpenAILike(id="openai/gpt-oss-120b", base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])

# Google ADK (via LiteLLM)
from google.adk.models.lite_llm import LiteLlm
model = LiteLlm(model="openai/openai/gpt-oss-120b", api_base="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
```

## JavaScript / TypeScript

### Vercel AI SDK

```ts
import { createOpenAICompatible } from "@ai-sdk/openai-compatible";
import { generateText } from "ai";

const groq = createOpenAICompatible({ name: "groq", baseURL: "https://api.groq.com/openai/v1", apiKey: process.env.GROQ_API_KEY });
const { text } = await generateText({ model: groq("openai/gpt-oss-120b"), prompt: "hello" });
```

### LangChain.js

```ts
import { ChatOpenAI } from "@langchain/openai";
const llm = new ChatOpenAI({ model: "openai/gpt-oss-120b", apiKey: process.env.GROQ_API_KEY,
  configuration: { baseURL: "https://api.groq.com/openai/v1" } });
```

## No-code

| Tool | Where to set it |
|---|---|
| **n8n** | Credentials → *OpenAI* → set **Base URL** to the provider's URL; pick the model by ID in the node. |
| **Dify** | Settings → Model Providers → **OpenAI-API-compatible** → add base URL, key and model name. |
| **Open WebUI** | Admin → Settings → Connections → **OpenAI API** → add the base URL and key. Models appear automatically. |

## Tips

- If a framework insists on a model name it knows, look for an "OpenAI-like" or "OpenAI-compatible" class (shown above).
- Tool calling, JSON mode and vision depend on the **model**, not the framework. Check the provider page.
- For embeddings, the same base URL usually serves `/embeddings`: see [embedding models](../models/embeddings.md).

More tools (Claude Code, Cursor, Codex CLI, OpenCode): **[Coding tools setup](../tools/coding-tools.md)**.

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
