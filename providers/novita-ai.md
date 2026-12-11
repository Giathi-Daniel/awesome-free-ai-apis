**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Novita AI

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> No automatic sign-up credit; $10 per referral (both sides); Duration: One-time

AI infrastructure for developers. Offers various open-source models including Llama and Mistral, with a focus on stability and ease of use.

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | No automatic sign-up credit; $10 per referral (both sides); Duration: One-time |
| Rate limit | 60 RPM |
| Daily / monthly limit | Credit-based |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.novita.ai/v3/openai` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://novita.ai/](https://novita.ai/) |
| Get an API key | [https://novita.ai/](https://novita.ai/) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| GLM 5.3 | `zai-org/glm-5.3` | chat | 1M | — |
| Qwen3.8 27B | `qwen/qwen3.8-27b` | chat | — | — |
| Llama 3.3 70B Instruct | `meta-llama/llama-3.3-70b-instruct` | chat | 131K | — |

## Quick start

### curl

```bash
export NOVITA_AI_API_KEY="your-key"
curl https://api.novita.ai/v3/openai/chat/completions \
  -H "Authorization: Bearer $NOVITA_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen/qwen3.8-27b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.novita.ai/v3/openai", api_key=os.environ["NOVITA_AI_API_KEY"])
reply = client.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-02 | Models no longer free | — |
| 2026-11-21 | Models no longer free | — |
| 2026-10-13 | Models no longer free | No longer in Novita's live model list. |
| 2026-10-04 | Models no longer free | No longer listed in the Novita public model catalog (Oct 2026 check). |
| 2026-10-04 | Free models added | — |

## Verification notes

Model-list check: Public model list: 1 of 3 listed models not found (meta-llama/llama-3.3-70b-instruct).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Novita%20AI%20%28https%3A%2F%2Fnovita.ai%2F%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.novita.ai%2Fv3%2Fopenai.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%2860%20RPM%3B%20Credit-based%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
