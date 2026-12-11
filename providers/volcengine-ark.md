**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Volcengine Ark (ByteDance Doubao)

![🎁 One-time trial](https://img.shields.io/badge/One-time%20trial-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Phone-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-3-D97757?style=flat-square)

> Free trial token quota for new accounts (amount not published)

> [!WARNING]
> - The provider does not publish the size of the free credit. Check your console after sign-up.

## At a glance

|  |  |
|---|---|
| Type | 🎁 One-time trial |
| What's free | Free trial token quota for new accounts (amount not published) |
| Rate limit | Up to 500 RPM and 1M TPM for the listed models (not guaranteed) |
| Daily / monthly limit | — |
| Sign-up | Phone verification required |
| Credit card | Not required |
| Phone verification | Required |
| OpenAI-compatible base URL | `https://ark.cn-beijing.volces.com/api/v3` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://www.volcengine.com/product/ark](https://www.volcengine.com/product/ark) |
| Get an API key | [https://www.volcengine.com/product/ark](https://www.volcengine.com/product/ark) |
| Last verified | 2026-12-10 |

## Free models (3)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Doubao Seed 2.1 Pro | `doubao-seed-2-1-pro-260915` | chat | 1M | — |
| Doubao Seed 2.1 Turbo | `doubao-seed-2-1-turbo-260628` | chat | 256K | — |
| Doubao Seed Evolving | `doubao-seed-evolving` | chat | 1M | — |

## Quick start

### curl

```bash
export VOLCENGINE_ARK_API_KEY="your-key"
curl https://ark.cn-beijing.volces.com/api/v3/chat/completions \
  -H "Authorization: Bearer $VOLCENGINE_ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "doubao-seed-2-1-pro-260915", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://ark.cn-beijing.volces.com/api/v3", api_key=os.environ["VOLCENGINE_ARK_API_KEY"])
reply = client.chat.completions.create(
    model="doubao-seed-2-1-pro-260915",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-29 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Volcengine%20Ark%20%28ByteDance%20Doubao%29%20%28https%3A%2F%2Fwww.volcengine.com%2Fproduct%2Fark%29.%20Base%20URL%3A%20https%3A%2F%2Fark.cn-beijing.volces.com%2Fapi%2Fv3.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Up%20to%20500%20RPM%20and%201M%20TPM%20for%20the%20listed%20models%20%28not%20guaranteed%29%3B%20%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
