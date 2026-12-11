**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# Nous Portal

![🟢 Permanent free tier](https://img.shields.io/badge/Permanent%20free%20tier-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Card-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-4-D97757?style=flat-square)

> $0 plan, but a payment method is required at sign-up (Stripe $0 checkout)

Nous Research's official API portal for their open-weight Hermes model family. Standing $0/month free tier; a payment method is required at sign-up (a $0 Stripe checkout, not charged), giving access to a rotating free-model catalog. Exact rate limits are not fully published — verify current numbers on portal.nousresearch.com before relying on it at scale.

> [!WARNING]
> - Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.

## At a glance

|  |  |
|---|---|
| Type | 🟢 Permanent free tier |
| What's free | $0 plan, but a payment method is required at sign-up (Stripe $0 checkout) |
| Rate limit | Standard rate limits (figures not published) |
| Daily / monthly limit | Free models only (no monthly credit) |
| Sign-up | Credit card required (usually not charged) |
| Credit card | Required (usually not charged) |
| Phone verification | Not required |
| OpenAI-compatible base URL | `https://inference-api.nousresearch.com/v1` |
| Native base URL | Same as above |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://portal.nousresearch.com](https://portal.nousresearch.com) |
| Get an API key | [https://portal.nousresearch.com](https://portal.nousresearch.com) |
| Last verified | 2026-12-10 |

## Free models (4)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| StepFun Step 3.7 Flash | `stepfun/step-3.7-flash:free` | chat | 262K | — |
| Upstage Solar Mini 4 | `upstage/solar-mini4:free` | chat | 524K | — |
| Qwen4 Max | `qwen/qwen4-max:free` | chat | 1M | — |
| Hunyuan Hy4 Flash | `tencent/hy4-flash:free` | chat | 1.1M | — |

## Quick start

### curl

```bash
export NOUS_PORTAL_API_KEY="your-key"
curl https://inference-api.nousresearch.com/v1/chat/completions \
  -H "Authorization: Bearer $NOUS_PORTAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "stepfun/step-3.7-flash:free", "messages": [{"role": "user", "content": "Say hi in five words"}]}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="https://inference-api.nousresearch.com/v1", api_key=os.environ["NOUS_PORTAL_API_KEY"])
reply = client.chat.completions.create(
    model="stepfun/step-3.7-flash:free",
    messages=[{"role": "user", "content": "Say hi in five words"}],
)
print(reply.choices[0].message.content)
```

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-12-06 | Models no longer free | — |
| 2026-11-18 | Models no longer free | No longer in the free catalog (checked against Nous Portal's own model catalog). |
| 2026-11-18 | Free models added | — |
| 2026-11-04 | Models no longer free | No longer in the free list of inference-api.nousresearch.com/v1/models (Nov 4, 2026). |
| 2026-11-04 | Free models added | — |
| 2026-10-21 | Models no longer free | Step 5 Preview is now paid on Nous Portal (live catalog, Oct 21 2026). |
| 2026-10-21 | Free models added | — |
| 2026-10-13 | Models no longer free | No longer in the Nous Portal model catalog (live /v1/models, Oct 2026). |

## Verification notes

Model-list check: Public model list: 4 of 4 listed models not found (upstage/solar-mini4:free, stepfun/step-3.7-flash:free, qwen/qwen4-max:free).

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20Nous%20Portal%20%28https%3A%2F%2Fportal.nousresearch.com%29.%20Base%20URL%3A%20https%3A%2F%2Finference-api.nousresearch.com%2Fv1.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28Standard%20rate%20limits%20%28figures%20not%20published%29%3B%20Free%20models%20only%20%28no%20monthly%20credit%29%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
