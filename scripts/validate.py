#!/usr/bin/env python3
"""Validate data/*.json. Run before every commit (CI runs it too).

    python scripts/validate.py
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
errors = []

def err(msg):
    errors.append(msg)

providers = json.loads((DATA / "providers.json").read_text())
models = json.loads((DATA / "models.json").read_text())
local = json.loads((DATA / "local-tools.json").read_text())

REQUIRED = ["id", "name", "tier", "website", "free_offer", "rate_limit", "quota", "signup", "card", "phone",
            "openai_compatible", "anthropic", "verified", "flags"]
TIERS = {"permanent", "renewable", "trial"}
URL = re.compile(r"^https?://[^\s]+$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Closed models must only appear on their owner's own platform (e.g. Gemini on Google).
CLOSED = re.compile(r"(?i)\b(claude|gpt-[4-9](?!-?oss)|gpt-4o|grok|o[134]-)")
OWNER_OK = {"google-ai-studio", "google-vertex-ai-express-mode", "vercel-ai-gateway"}

ids = set()
for p in providers:
    pid = p.get("id", "?")
    for k in REQUIRED:
        if k not in p:
            err(f"{pid}: missing field '{k}'")
    if pid in ids:
        err(f"{pid}: duplicate id")
    ids.add(pid)
    if not re.fullmatch(r"[a-z0-9-]+", pid):
        err(f"{pid}: id must be lowercase-kebab-case")
    if p.get("tier") not in TIERS:
        err(f"{pid}: tier must be one of {sorted(TIERS)}")
    for k in ["website", "key_url", "base_url", "native_url", "anthropic_url"]:
        v = p.get(k)
        if v and not URL.match(v):
            err(f"{pid}: {k} is not a URL: {v!r}")
    if not p.get("website"):
        err(f"{pid}: website is required")
    if not DATE.match(p.get("verified", "")):
        err(f"{pid}: verified must be YYYY-MM-DD")
    if not (p.get("free_offer") or p.get("quota")):
        err(f"{pid}: say what is free (free_offer or quota)")
    if p.get("openai_compatible") and not (p.get("base_url") or p.get("flags") and "limited-time" in p["flags"]):
        err(f"{pid}: OpenAI-compatible providers need a base_url")

local_ids = {t["id"] for t in local}
for m in models:
    if m["provider"] not in ids and m["provider"] not in local_ids:
        err(f"model {m.get('name')}: unknown provider '{m['provider']}'")
    if not m.get("name"):
        err(f"model with id {m.get('id')}: missing name")
    if m["provider"] in ids and m["provider"] not in OWNER_OK and CLOSED.search(f"{m.get('name')} {m.get('id')}"):
        err(f"model {m['name']} on {m['provider']}: closed models resold for free are not allowed (see CONTRIBUTING.md)")

if errors:
    print(f"{len(errors)} problem(s) in data/:")
    print("\n".join("  - " + e for e in errors))
    sys.exit(1)
print(f"OK: {len(providers)} providers, {len(models)} models, {len(local)} local tools")
