---
description: Re-verify a provider against its official page and update the data
argument-hint: <provider id>
---

Re-verify the provider `$ARGUMENTS`.

1. Read its entry in `data/providers.json` and its models in `data/models.json`.
2. Fetch the provider's **official** pricing, limits and model pages (`website`, `key_url`, and any docs they link). Do not use third-party lists as proof.
3. Compare every field: free offer, rate limit, quota, card/phone, base URLs, Anthropic endpoint, and which models are still free.
4. Update the JSON with exactly what the official pages say, set `verified` to today, add or remove flags, and add an entry at the top of `data/changes.json` for anything that changed. If the free tier is gone, move it to `data/ended.json` and remove its models.
5. Run `python scripts/validate.py && python scripts/build.py`, then show me a short summary of what changed with the source URLs.
