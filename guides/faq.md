<!-- nav -->
**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**
<!-- /nav -->

# ❓ FAQ

### Are these APIs really free?

Yes, within limits. None of them is unlimited: every free tier has a rate limit, a daily cap or a credit amount, all listed on each [provider page](../providers/README.md). The only truly unlimited option is running models [locally](../local/README.md).

### What's the difference between the three types?

- 🟢 **Permanent free tier:** ongoing free access; quotas reset every minute/day/month.
- 🔁 **Renewable credits:** a free allowance that refills (daily tokens, $1 every 4 weeks, $5/month…).
- 🎁 **One-time trial:** a credit or token grant at sign-up. When it's gone, it's gone.

### Why isn't [some famous provider] here?

Either it has no free API tier right now, or its free tier ended. Check the [graveyard](../changelog/graveyard.md): DeepSeek, Mistral, Together, SambaNova, Hugging Face credits, GitHub Models, xAI and others all changed in 2026. If one comes back, open an issue.

### Why don't you list free GPT / Claude / Grok APIs?

Sites that hand out "free" closed models are almost always reselling shared, leaked or abused keys. They break the model owners' terms, they disappear, and they can log everything you send. This list only includes providers that serve **their own models** or **open-weight models**, or official free tiers from the model owner (like Gemini in Google AI Studio).

### My key stopped working. What happened?

In order of likelihood: (1) you hit the daily cap, so wait for the reset; (2) the model you call was moved to paid or retired, so call `GET /models` and pick another; (3) the free tier changed, so check the provider page and the [change log](../changelog/free-tier-changes.md).

### What does "OpenAI-compatible" mean?

The provider accepts the same request format as OpenAI's Chat Completions API, so the official `openai` SDKs (and nearly every framework) work by changing `base_url`. At the last check, 84 of the 89 providers here were OpenAI-compatible.

### What does "Anthropic-compatible" mean?

The provider also accepts the Anthropic Messages API (`/v1/messages`). That's what **Claude Code** uses, so these work in Claude Code with no proxy. See [Claude Code with free models](claude-code-with-free-models.md).

### Can I use free tiers in production?

You can, but plan for them to change. Use providers whose terms allow it, run [failover](failover-and-rate-limits.md) across at least two, and keep a paid fallback. Read [Privacy & commercial use](privacy-and-commercial-use.md).

### Is it OK to create several accounts to get more quota?

No. It breaks almost every provider's terms, and abuse is the number-one reason free tiers get shut down. Stack **different** providers instead.

### Which free model is the "best"?

It changes monthly. As a rule of thumb in December 2026: **Gemini 3.8 Flash** (Google AI Studio) as the all-rounder, **GPT-OSS 120B** and **Qwen3.8 27B** for broad availability, **GLM-4.7-Flash** and **DeepSeek V4 Flash** for coding agents, and **Nemotron 3.5 Lightning** / **Nemotron 3 Ultra** for long context. See [models on many providers](../models/multi-provider.md).

### How often is this list checked?

Every provider has a "last verified" date. The data lives in [`data/`](../data), a monthly CI job checks every link, and changes are logged in the [change log](../changelog/free-tier-changes.md). Spot something out of date? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose).

<!-- footer -->

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

**[🏠 Home](../README.md)** · **[🔑 Providers](../providers/README.md)** · **[🧠 Models](../models/README.md)** · **[🤖 Claude Code](../guides/claude-code-with-free-models.md)** · **[🚀 Quickstart](../guides/quickstart.md)** · **[💻 Local](../local/README.md)** · **[🪦 Graveyard](../changelog/graveyard.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-free-ai-apis?style=for-the-badge&logo=github&label=Star&color=D97757)](https://github.com/RitOnchain/awesome-free-ai-apis)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified 2026-12-11 · Found a change? [Open an issue](https://github.com/RitOnchain/awesome-free-ai-apis/issues/new/choose)</sub>
<!-- /footer -->
