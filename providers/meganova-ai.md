**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# MegaNova AI

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-10-D97757?style=flat-square)

> Tier 1: 50-500 free-model requests/day (varies by model)

An OpenAI-compatible inference platform with a large role-play and fine-tune catalog. The free Tier 1 needs only registration ("no credit card required") and gives daily request quotas on free models under 100B parameters. The keyless /v1/models catalog shows these models at $0.

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | Tier 1 (free): 20-200 RPM |
| Daily / monthly limit | Tier 1: 50-500 free-model requests/day (varies by model) |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.meganova.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://docs.meganova.ai/tiers](https://docs.meganova.ai/tiers) |
| Get an API key | [https://docs.meganova.ai/tiers](https://docs.meganova.ai/tiers) |
| Last verified | 2026-12-10 |

## Free models (10)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Manta Pro 1.0 | `meganova-ai/manta-pro-1.0` | chat | 65K | — |
| Manta Flash 1.0 | `meganova-ai/manta-flash-1.0` | chat | 16K | — |
| Manta Mini 1.0 | `meganova-ai/manta-mini-1.0` | chat | 8K | — |
| Mistral Small 3.2 24B | `mistralai/Mistral-Small-3.2-24B-Instruct-2506` | chat | 8K | — |
| L3.3 MS Nevoria 70B | `Steelskull/L3.3-MS-Nevoria-70b` | chat | 65K | — |
| L3 70B Euryale v2.1 | `Sao10K/L3-70B-Euryale-v2.1` | chat | 8K | — |
| GLM 4.7 Flash (needs $1 top-up per third-party list) | `zai-org/GLM-4.7-Flash` | chat | 131K | — |
| L3 8B Stheno v3.2 | `Sao10K/L3-8B-Stheno-v3.2` | chat | 8K | — |
| Sapphira L3.3 70B | `BruhzWater/Sapphira-L3.3-70b-0.1` | chat | 66K | — |
| MN Violet Lotus 12B | `FallenMerick/MN-Violet-Lotus-12B` | chat | 66K | — |

## Quick start

### curl

```bash
export MEGANOVA_AI_API_KEY="your-key"
curl https://api.meganova.ai/v1/chat/completions \
  -H "Authorization: Bearer $MEGANOVA_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "zai-org/GLM-4.7-Flash", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.meganova.ai/v1", api_key=os.environ["MEGANOVA_AI_API_KEY"])
reply = client.chat.completions.create(
    model="zai-org/GLM-4.7-Flash",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-18 | Free models added | — |
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20MegaNova%20AI%20%28https%3A%2F%2Fdocs.meganova.ai%2Ftiers%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.meganova.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Tier%201%20%28free%29%3A%2020-200%20RPM%3B%20Tier%201%3A%2050-500%20free-model%20requests%2Fday%20%28varies%20by%20model%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
