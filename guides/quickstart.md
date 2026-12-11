<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**
<!-- /nav -->

# 🚀 Quickstart: your first free AI API call in 2 minutes

Almost every provider in this repo speaks the **OpenAI Chat Completions** format. To switch providers you only change **three things**:

| What | Where to find it |
|---|---|
| **Base URL** | On every [provider page](../providers/README.md) |
| **API key** | The "Get key" link on the provider page |
| **Model ID** | The "Free models" table on the provider page |

## 1. Get a free key (no card)

Pick one. Each takes about 2 minutes:

- **[Google AI Studio](../providers/google-ai-studio.md)**: Gemini Flash models, long context, images. Sign in with Google.
- **[Groq](../providers/groq.md)**: the fastest responses (GPT-OSS 120B, Qwen3.8 27B, Whisper).
- **[OpenRouter](../providers/openrouter.md)**: dozens of `:free` models behind one key.
- **No account at all:** [BlockRun](../providers/blockrun.md) (no key) or [Kilo AI Gateway](../providers/kilo-ai-gateway.md) (anonymous, 200 requests/hour per IP).

Put it in your environment:

```bash
export GROQ_API_KEY="gsk_..."        # never commit keys to git
```

## 2. Make a call

### curl

```bash
curl https://api.groq.com/openai/v1/chat/completions \
  -H "Authorization: Bearer $GROQ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-oss-120b", "messages": [{"role": "user", "content": "Explain rate limits in one line"}]}'
```

### Python

```bash
pip install openai
```

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"])
reply = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "Explain rate limits in one line"}],
)
print(reply.choices[0].message.content)
```

### JavaScript / TypeScript

```bash
npm install openai
```

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.groq.com/openai/v1", apiKey: process.env.GROQ_API_KEY });
const reply = await client.chat.completions.create({
  model: "openai/gpt-oss-120b",
  messages: [{ role: "user", content: "Explain rate limits in one line" }],
});
console.log(reply.choices[0].message.content);
```

### Zero sign-up (try it right now)

```bash
curl https://blockrun.ai/api/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "nvidia/nemotron-3.5-lightning", "messages": [{"role": "user", "content": "hello"}]}'
```

## 3. Switch provider in one line

Same code, different provider: change the base URL, key and model.

| Provider | `base_url` | Example `model` |
|---|---|---|
| [Google AI Studio](../providers/google-ai-studio.md) | `https://generativelanguage.googleapis.com/v1beta/openai` | `gemini-3.8-flash` |
| [Groq](../providers/groq.md) | `https://api.groq.com/openai/v1` | `openai/gpt-oss-120b` |
| [OpenRouter](../providers/openrouter.md) | `https://openrouter.ai/api/v1` | `google/gemma-4-31b-it:free` |
| [NVIDIA NIM](../providers/nvidia-nim.md) | `https://integrate.api.nvidia.com/v1` | `z-ai/glm-5.3-flash` |
| [Z.AI](../providers/z-ai.md) | `https://api.z.ai/api/paas/v4` | `glm-4.7-flash` |
| [Cloudflare Workers AI](../providers/cloudflare-workers-ai.md) | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` | `@cf/openai/gpt-oss-120b` |
| [Ollama (local)](../local/README.md) | `http://localhost:11434/v1` | `gpt-oss:20b` |

## 4. List the models your key can use

Free model lists change weekly. Ask the provider directly:

```bash
curl https://api.groq.com/openai/v1/models -H "Authorization: Bearer $GROQ_API_KEY"
```

## Next steps

- Hit a limit? → [Failover & rate limits](failover-and-rate-limits.md) (and the ready-made [failover client](../examples/python/failover.py))
- Want it in Claude Code? → [Claude Code with free models](claude-code-with-free-models.md)
- Building an agent or RAG app? → [Frameworks](frameworks.md)

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
