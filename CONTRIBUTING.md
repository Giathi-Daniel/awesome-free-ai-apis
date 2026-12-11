<!-- nav -->
**[🏠 Home](README.md)** · **[🔑 Providers](providers/README.md)** · **[🧠 Models](models/README.md)** · **[🤖 Claude Code](guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](guides/quickstart.md)** · **[💻 Local](local/README.md)** · **[🪦 Graveyard](changelog/graveyard.md)**
<!-- /nav -->

# 🙌 Contributing

Thanks for helping keep this list honest. Free tiers change every week, so **every fix counts**, even a single number.

## The quickest way

- **Spotted a change or a dead link?** [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose) with a link to the provider's official page. That's enough.
- **Found a new free API?** Use the "Suggest a provider" issue template, or send a PR (below).
- **Using Claude Code?** Open this repo and run `/add-provider <pricing-page-url>` or `/verify-provider <id>`. Claude does the edit and the checks for you.

## How the repo works

All tables and provider pages are **generated** from the JSON files in [`data/`](data):

| File | What's in it |
|---|---|
| `data/providers.json` | One entry per provider: tier, limits, URLs, sign-up friction, notes |
| `data/models.json` | One entry per free model per provider |
| `data/changes.json` | The change log (newest first) |
| `data/ended.json` | The graveyard |
| `data/local-tools.json`, `data/coding-tools.json`, `data/best-picks.json` | Local runners, tool setup, best picks |

To change anything:

```bash
# 1. edit data/*.json
python scripts/validate.py     # 2. check the data
python scripts/build.py        # 3. regenerate README.md, providers/, models/, local/, changelog/
git add -A && git commit       # 4. commit data + generated files together
```

Never edit a generated file by hand (README.md, `providers/`, `models/`, `local/`, `changelog/`, `tools/coding-tools.md`): CI fails if they don't match `data/`. To change README text, edit `README.template.md`.

## What gets in

A provider is listed when **all** of these are true:

1. ✅ It gives **API access** (not just a chat website) that is **free**: a permanent free tier, renewing credits, or a one-time trial.
2. ✅ The free offer is stated on the provider's **own official page** (pricing, docs or terms). Third-party lists don't count as proof.
3. ✅ It serves **its own models or open-weight models**, or it's the model owner's official free tier (e.g. Gemini in Google AI Studio).
4. ❌ **No resellers of closed models.** Services that give away "free GPT / Claude / Grok" from shared or reverse-engineered keys are rejected, however popular they are.
5. ❌ No services that require crypto deposits, Discord-only keys, or browser-cookie scraping.

## Provider entry format

```json
{
  "id": "example-ai",
  "name": "Example AI",
  "tier": "permanent",
  "website": "https://example.ai/pricing",
  "key_url": "https://example.ai/keys",
  "base_url": "https://api.example.ai/v1",
  "native_url": "",
  "anthropic_url": "",
  "anthropic": false,
  "free_offer": "Free tier on 3 open models",
  "rate_limit": "20 requests/minute",
  "quota": "1,000 requests/day",
  "signup": "Email / account sign-up (no card)",
  "card": false,
  "phone": false,
  "openai_compatible": true,
  "extra_setup": "",
  "notes": "One or two sentences in plain English: what it is, what's free, the catch.",
  "verification": "",
  "verified": "2026-12-10",
  "flags": [],
  "new": true
}
```

`tier` is `permanent`, `renewable` or `trial`. `flags` can include `limited-time`, `amount-unpublished`, `models-unconfirmed`, `logs-prompts`, `base-url-unconfirmed`, `not-chat`, `terms-unpublished`.

When a free tier **ends**, move the provider from `providers.json` to `ended.json`, remove its models, and add a line to `changes.json`. Nothing is deleted silently.

## Style

Plain English, short sentences, numbers exactly as the provider states them, and today's date in `verified`. No marketing words ("blazing", "revolutionary").

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](README.md)** · **[🔑 Providers](providers/README.md)** · **[🧠 Models](models/README.md)** · **[🤖 Claude Code](guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](guides/quickstart.md)** · **[💻 Local](local/README.md)** · **[🪦 Graveyard](changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
