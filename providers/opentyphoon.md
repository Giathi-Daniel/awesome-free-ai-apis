**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# OpenTyphoon (Typhoon API)

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Email-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-2-D97757?style=flat-square)

> No daily cap published

Typhoon is a family of Thai-English language models from SCB 10X. Its OpenAI-compatible API is a research showcase and free to use: Typhoon 2.5 30B A3B instruct at 5 requests/second and 200 requests/minute, plus Typhoon OCR and speech recognition. Usage data is collected to improve the models. Best for Thai-language apps.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | Free tier with the limits below |
| Rate limit | 5 requests/second, 200 RPM (text models); 20 RPM for OCR |
| Daily / monthly limit | No daily cap published |
| Sign-up | Email / account sign-up (no card) |
| Credit card | Not required |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://api.opentyphoon.ai/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://opentyphoon.ai](https://opentyphoon.ai) |
| Get an API key | [https://opentyphoon.ai](https://opentyphoon.ai) |
| Last verified | 2026-12-10 |

## Free models (2)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Typhoon 2.5 30B A3B Instruct | `typhoon-v2.5-30b-a3b-instruct` | chat | — | — |
| Typhoon OCR 1.5 | `typhoon-ocr-v1.5` | ocr | — | — |

## Quick start

### curl

```bash
export OPENTYPHOON_API_KEY="your-key"
curl https://api.opentyphoon.ai/v1/chat/completions \
  -H "Authorization: Bearer $OPENTYPHOON_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "typhoon-v2.5-30b-a3b-instruct", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://api.opentyphoon.ai/v1", api_key=os.environ["OPENTYPHOON_API_KEY"])
reply = client.chat.completions.create(
    model="typhoon-v2.5-30b-a3b-instruct",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20OpenTyphoon%20%28Typhoon%20API%29%20%28https%3A%2F%2Fopentyphoon.ai%29.%20Base%20URL%3A%20https%3A%2F%2Fapi.opentyphoon.ai%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%285%20requests%2Fsecond%2C%20200%20RPM%20%28text%20models%29%3B%2020%20RPM%20for%20OCR%3B%20No%20daily%20cap%20published%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
