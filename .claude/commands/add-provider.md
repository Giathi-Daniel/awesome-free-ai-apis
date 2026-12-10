---
description: Add a new free provider from its official pricing page
argument-hint: <official pricing or docs URL>
---

Add a new free provider from: $ARGUMENTS

1. Fetch that page and the provider's docs. Confirm the free offer **on the provider's own pages**.
2. Check the rules in `CONTRIBUTING.md` ("What gets in"). If it resells closed models it doesn't own, or the free offer can't be confirmed, stop and tell me why.
3. Make sure it isn't already in `data/providers.json` or `data/ended.json`.
4. Add a provider entry (format in `CONTRIBUTING.md`, `"new": true`, today's date in `verified`) and its free models to `data/models.json` with exact model IDs, context and vision.
5. Add a "New free provider" entry at the top of `data/changes.json`.
6. Run `python scripts/validate.py && python scripts/build.py` and show me the new `providers/<id>.md`.
