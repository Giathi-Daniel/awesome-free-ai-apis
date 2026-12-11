**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# SimpleLLM

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-2-D97757?style=flat-square)

> Free-model hourly/daily request and token allowances (values per account, not published)

An EU-based OpenAI-compatible chat API whose zero-price "free" tier models work without credit. The rate-limit endpoint reports free-model hourly and daily request and token counters separately from the general per-minute bucket. (Details partly based on third-party sources; check the provider's own page before relying on it.)

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | Account-specific (read via GET /v1/rate-limit) |
| Daily / monthly limit | Free-model hourly/daily request and token allowances (values per account, not published) |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.simplellm.eu/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://simplellm.eu/docs/](https://simplellm.eu/docs/) |
| Get an API key | [https://simplellm.eu/docs/](https://simplellm.eu/docs/) |
| Last verified | 2026-12-10 |

## Free models (2)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Llama 3.1 8B Free | `free-Llama-3.1-8B-Instruct` | chat | 131K | — |
| Gemma E4B Free | `free-gemma-4-E4B` | chat | 50K | — |

## Quick start

### curl

```bash
export SIMPLELLM_API_KEY="your-key"
curl https://api.simplellm.eu/v1/chat/completions \
  -H "Authorization: Bearer $SIMPLELLM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "free-Llama-3.1-8B-Instruct", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.simplellm.eu/v1", api_key=os.environ["SIMPLELLM_API_KEY"])
reply = client.chat.completions.create(
    model="free-Llama-3.1-8B-Instruct",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-28 | Models no longer free | Not available for free at SimpleLLM any more. |
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20SimpleLLM%20%28https%3A%2F%2Fsimplellm.eu%2Fdocs%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.simplellm.eu%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Account-specific%20%28read%20via%20GET%20%2Fv1%2Frate-limit%29%3B%20Free-model%20hourly%2Fdaily%20request%20and%20token%20allowances%20%28values%20per%20account%2C%20not%20published%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
