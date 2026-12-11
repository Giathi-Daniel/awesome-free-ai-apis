<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**
<!-- /nav -->

# 🔒 Privacy & commercial use

"Free" is often paid with **data**. Before you send anything real, know who can see it and whether you're allowed to ship with it.

## The short version

| Situation | Safe choice |
|---|---|
| Personal, client or company data | **Local** ([Ollama, LM Studio](../local/README.md)) or a provider with a written **zero-retention** policy |
| EU personal data (GDPR) | EU-hosted: [OVH AI Endpoints](../providers/ovh-ai-endpoints.md), [Munito](../providers/munito.md), [Regolo](../providers/regolo-ai.md), [Scaleway](../providers/scaleway-generative-apis.md) |
| Open-source code, public data, learning | Any provider in this repo |
| A commercial product | A provider whose terms allow production use, **with a paid fallback ready** |

## Providers that say they log or use prompts

These were written into the provider notes at verification time. Always read the current terms yourself.

| Provider | What they say |
|---|---|
| [Logfare](../providers/logfare.md) | Logs every request (prompts, completions, metadata); may use it, PII-scrubbed, in internal evaluation datasets. Opt-out page available. |
| [FreeInference](../providers/freeinference.md) | Research service; requests may be logged for research, and anonymised agent traces have been published. |
| [Google AI Studio](../providers/google-ai-studio.md) | Free-tier prompts may be used to improve Google products. |
| [OpenTyphoon](../providers/opentyphoon.md) | Usage data is collected to improve the models. |
| [BlockRun](../providers/blockrun.md) | Free models run on free upstream tiers whose terms may let the host use prompts. |
| Gateways' `:free` models ([OpenRouter](../providers/openrouter.md), [Kilo](../providers/kilo-ai-gateway.md), [AIHubMix](../providers/aihubmix.md)…) | The upstream host of a free route may log or train on inputs. Check each model's data policy. |

Providers that advertise **zero data retention** include [Munito](../providers/munito.md), [Regolo](../providers/regolo-ai.md) and [Wallaby](../providers/wallaby.md) (no content logging).

## Commercial use

- **Trial keys can be evaluation-only.** Example: [Cohere](../providers/cohere.md) trial keys (1,000 calls/month) are for testing, not production.
- **Some models have their own licence** (e.g. non-commercial research licences on certain open-weight models). The provider being free doesn't change the model licence.
- **Nobody guarantees uptime on a free tier.** Production apps need a paid fallback, or at least [failover](failover-and-rate-limits.md) across providers.
- **Region limits:** some free tiers are blocked in certain countries (e.g. Gemini API regional availability), and China platforms often need real-name verification.

## Good hygiene

1. Keep keys in environment variables or a secrets manager, **never in git** (this repo's `.gitignore` already ignores `.env`).
2. Give each app its own key so you can revoke one without breaking the rest.
3. Strip names, emails and IDs from prompts when you don't need them.
4. Prefer providers that publish their data policy, and re-check it when the free tier changes.

> [!NOTE]
> This page is practical guidance, not legal advice. Terms change; the provider's own terms always win.

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
