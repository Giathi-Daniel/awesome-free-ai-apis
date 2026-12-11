**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# BlockRun 🆕

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-No%20account-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-9-D97757?style=flat-square)

> 9 open models free with no key, no sign-up and no wallet

Keyless OpenAI-compatible endpoint for 9 free open models (Nemotron 3.5 Lightning, Nemotron 3 Ultra 550B, Step 5 Preview, MiniMax M3.1 Flash and more). When the model you ask for is saturated, another free model answers: read the "model" field of the reply. Free hosts may use prompts to improve their service, so do not send sensitive data.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | 9 open models free with no key, no sign-up and no wallet |
| Rate limit | Not published (busy free models are answered by another free model) |
| Daily / monthly limit | No published cap |
| Sign-up | None (no account, no key) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://blockrun.ai/api/v1` |
| Native base URL | — |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://blockrun.ai/free](https://blockrun.ai/free) |
| Get an API key | [https://blockrun.ai/free](https://blockrun.ai/free) |
| Last verified | 2026-12-10 |

## Free models (9)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Nemotron 3.5 Super 120B | `nvidia/nemotron-3-super-120b` | chat | 131K | ✅ |
| Nemotron 3 Nano Omni 30B A3B Reasoning | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | chat | 256K | ✅ |
| Nemotron 3.5 Lightning | `nvidia/nemotron-3.5-lightning` | chat | 1M | — |
| Nemotron 3 Ultra 550B | `nvidia/nemotron-3-ultra-550b` | chat | 1M | — |
| Laguna XS 2.1 | `poolside/laguna-xs-2.1` | chat | 131K | — |
| Nemotron 3.5 Bolt | `nvidia/nemotron-3.5-bolt` | chat | 131K | ✅ |
| MiniMax M3.1 Flash | `nvidia/minimax-m3.1-flash` | chat | 1M | — |
| Step 5 Preview | `stepfun/step-5-preview` | chat | 1M | ✅ |
| Inkling 2 Small | `thinkingmachines/inkling-2-small` | chat | 1M | ✅ |

## Quick start

### curl

```bash
export BLOCKRUN_API_KEY="your-key"
curl https://blockrun.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $BLOCKRUN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "nvidia/nemotron-3-super-120b", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://blockrun.ai/api/v1", api_key=os.environ["BLOCKRUN_API_KEY"])
reply = client.chat.completions.create(
    model="nvidia/nemotron-3-super-120b",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-10 | New free provider | 9 open models free with no key, no sign-up and no wallet. |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20BlockRun%20%28https%3A%2F%2Fblockrun.ai%2Ffree%29.%20Base%20URL%3A%20https%3A%2F%2Fblockrun.ai%2Fapi%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Not%20published%20%28busy%20free%20models%20are%20answered%20by%20another%20free%20model%29%3B%20No%20published%20cap%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
