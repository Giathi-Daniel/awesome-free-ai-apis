**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**


# IBM watsonx.ai (Lite plan)

![🔁 Renewable credits](https://img.shields.io/badge/Renewable%20credits-D97757?style=flat-square) ![signup](https://img.shields.io/badge/sign--up-Card-1F1E1D?style=flat-square) ![models](https://img.shields.io/badge/free_models-5-D97757?style=flat-square)

> 300,000 tokens/month + 20 CUH/month

IBM's free tier ("Toolbox playground" / watsonx.ai Runtime Lite) includes up to 300,000 foundation-model tokens and 20 Capacity Unit Hours per month. Inference goes through the watsonx REST API with an IBM Cloud IAM token and a project or space ID. (Details partly based on third-party sources; check the provider's own page before relying on it.)

## At a glance

|  |  |
|---|---|
| Type | 🔁 Renewable credits |
| What's free | Free tier with the limits below |
| Rate limit | About 2 requests/second (Lite) |
| Daily / monthly limit | 300,000 tokens/month + 20 CUH/month |
| Sign-up | Credit card required (usually not charged) |
| Credit card | Required (usually not charged) |
| Phone verification | Not required |
| OpenAI-compatible base URL | — |
| Native base URL | `https://us-south.ml.cloud.ibm.com/ml/v1/text/chat?version=2025-02-11` |
| Anthropic-compatible URL | — |
| Extra setup | None |
| Website | [https://www.ibm.com/products/watsonx-ai/pricing](https://www.ibm.com/products/watsonx-ai/pricing) |
| Get an API key | [https://www.ibm.com/products/watsonx-ai/pricing](https://www.ibm.com/products/watsonx-ai/pricing) |
| Last verified | 2026-12-10 |

## Free models (5)

| Model | Model ID (send this) | Type | Context | Vision |
|---|---|---|---|---|
| Granite 4 H Small | `ibm/granite-4-h-small` | chat | 131K | — |
| Llama 3.3 70B Instruct | `meta-llama/llama-3-3-70b-instruct` | chat | 131K | — |
| Llama 4 Maverick | `meta-llama/llama-4-maverick-17b-128e-instruct-fp8` | chat | 131K | ✅ |
| GPT-OSS 120B | `openai/gpt-oss-120b` | chat | 131K | — |
| Mistral Small 3.1 24B | `mistralai/mistral-small-3-1-24b-instruct-2503` | chat | 128K | — |

## Quick start

This provider uses its own (non-OpenAI) API at `https://us-south.ml.cloud.ibm.com/ml/v1/text/chat?version=2025-02-11`. See the [official docs](https://www.ibm.com/products/watsonx-ai/pricing) for the request format, or put [LiteLLM](https://docs.litellm.ai) in front of it to get an OpenAI-compatible endpoint.

### Claude Code

No native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).

## Recent changes

| Date | Change | Details |
|---|---|---|
| 2026-11-04 | New free provider | — |

[![Ask Claude](https://img.shields.io/badge/Ask_Claude_to_set_it_up-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20want%20to%20use%20the%20free%20tier%20of%20IBM%20watsonx.ai%20%28Lite%20plan%29%20%28https%3A%2F%2Fwww.ibm.com%2Fproducts%2Fwatsonx-ai%2Fpricing%29.%20Base%20URL%3A%20see%20docs.%20Walk%20me%20through%20getting%20a%20key%2C%20making%20my%20first%20call%20in%20Python%2C%20and%20staying%20inside%20the%20free%20limits%20%28About%202%20requests%2Fsecond%20%28Lite%29%3B%20300%2C000%20tokens%2Fmonth%20%2B%2020%20CUH%2Fmonth%29.%20Also%20suggest%202%20fallback%20providers%20from%20https%3A%2F%2Fgithub.com%2FRitOnchain%2Fawesome-free-ai-apis.)

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
