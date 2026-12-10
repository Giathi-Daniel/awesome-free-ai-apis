#!/usr/bin/env python3
"""Build every generated page of the repo from data/*.json.

    python scripts/build.py           # write all generated files
    python scripts/build.py --check   # exit 1 if any generated file is out of date (used in CI)

Generated: README.md (from README.template.md), providers/, models/, local/,
changelog/, tools/coding-tools.md. Hand-written pages live in guides/, examples/
and the repo root, and are never touched by this script.
"""
import collections, json, pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPO = "RitOnchain/awesome-free-ai-apis"
GH = f"https://github.com/{REPO}"
ORANGE = "D97757"

def load(name):
    return json.loads((DATA / f"{name}.json").read_text())

PROVIDERS = load("providers")
MODELS = load("models")
CHANGES = load("changes")
ENDED = load("ended")
LOCAL = load("local-tools")
CODING = load("coding-tools")
PICKS = load("best-picks")
NOTES = load("usage-notes")
BYID = {p["id"]: p for p in PROVIDERS}
LOCALID = {t["id"]: t for t in LOCAL}
API_MODELS = [m for m in MODELS if m["provider"] in BYID]
LOCAL_MODELS = [m for m in MODELS if m["provider"] in LOCALID]
VERIFIED = max(p["verified"] for p in PROVIDERS)

TIER_ORDER = ["permanent", "renewable", "trial"]
TIER_LABEL = {"permanent": "🟢 Permanent free tier", "renewable": "🔁 Renewable credits", "trial": "🎁 One-time trial"}
TIER_SHORT = {"permanent": "🟢 Free tier", "renewable": "🔁 Renews", "trial": "🎁 Trial"}
TIER_PAGE = {"permanent": "permanent-free.md", "renewable": "renewable-credits.md", "trial": "trial-credits.md"}
FLAG_TEXT = {
    "models-unconfirmed": "Some listed model IDs were not found in the provider's public model list at the last check. Call `GET /models` with your key to see what is live.",
    "amount-unpublished": "The provider does not publish the size of the free credit. Check your console after sign-up.",
    "terms-unpublished": "Free-trial terms are not published. Treat this as unconfirmed.",
    "limited-time": "The provider calls this free offer limited-time. It may end without notice.",
    "logs-prompts": "Every request is logged and may be used for research or evaluation. Never send private data.",
    "base-url-unconfirmed": "The base URL comes from the provider's integration docs. Confirm it in your dashboard if a call fails.",
    "not-chat": "Not a chat LLM API: embeddings, reranking or retrieval only.",
}

# --------------------------------------------------------------------------- helpers

def cell(v):
    v = "" if v is None else str(v)
    return v.replace("|", "\\|").replace("\n", " ").strip() or "—"

def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    out += ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]
    return "\n".join(out)

def short(s, n=110):
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"

def yn(b):
    return "✅" if b else "—"

def rel(from_dir, path):
    """Relative link from a page in from_dir ('' = root) to a repo path."""
    depth = 0 if not from_dir else from_dir.count("/") + 1
    return "../" * depth + path

def plink(p, from_dir=""):
    star = " 🆕" if p.get("new") else ""
    return f"[{p['name']}]({rel(from_dir, 'providers/' + p['id'] + '.md')}){star}"

def ask_claude(prompt, label="Ask_Claude"):
    q = urllib.parse.quote(prompt, safe="")
    return f"[![Ask Claude](https://img.shields.io/badge/{label}-→-{ORANGE}?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q={q})"

def model_count(pid):
    return sum(1 for m in API_MODELS if m["provider"] == pid)

def sort_key(p):
    # friction first (no card, no phone), then more models
    return (TIER_ORDER.index(p["tier"]), p["card"], p["phone"], -model_count(p["id"]), p["name"].lower())

def ctx(n):
    if not n:
        return "—"
    if n >= 1_000_000:
        return f"{round(n/1_000_000, 1):g}M"
    return f"{round(n/1000):g}K"

def friction(p):
    if p["card"]:
        return "💳 Card"
    if p["phone"]:
        return "📱 Phone"
    if (p.get("signup") or "").lower().startswith("none"):
        return "🔓 No account"
    return "✉️ Email"

def is_china(p):
    hay = " ".join([p["website"], p["base_url"], p["notes"]]).lower()
    return p["phone"] or ".cn" in hay or "china" in hay or "mainland" in hay

def counts():
    fams = {m["family"] or m["name"] for m in API_MODELS}
    return {
        "providers": len(PROVIDERS),
        "permanent": sum(p["tier"] == "permanent" for p in PROVIDERS),
        "renewable": sum(p["tier"] == "renewable" for p in PROVIDERS),
        "trial": sum(p["tier"] == "trial" for p in PROVIDERS),
        "models": len(API_MODELS),
        "families": len(fams),
        "nocard": sum(not p["card"] for p in PROVIDERS),
        "anthropic": sum(p["anthropic"] for p in PROVIDERS),
        "local": len(LOCAL),
        "ended": len(ENDED),
        "changes": len(CHANGES),
        "new": sum(bool(p.get("new")) for p in PROVIDERS),
    }

C = counts()

NAV = ("**[🏠 Home]({r}README.md)** · **[🔑 Providers]({r}providers/README.md)** · **[🧠 Models]({r}models/README.md)** · "
       "**[🤖 Claude Code]({r}guides/claude-code-with-free-models.md)** · **[🚀 Quickstart]({r}guides/quickstart.md)** · "
       "**[💻 Local]({r}local/README.md)** · **[🪦 Graveyard]({r}changelog/graveyard.md)**")

FOLLOW = ("[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)"
          " [![Star](https://img.shields.io/github/stars/" + REPO + "?style=for-the-badge&logo=github&label=Star&color=" + ORANGE + ")](" + GH + ")")

def header(from_dir):
    r = rel(from_dir, "")
    return NAV.format(r=r) + "\n\n"

def footer(from_dir):
    r = rel(from_dir, "")
    return f"""

---

> [!TIP]
> **Free limits change every week.** I post new free AI APIs, models and Claude tricks almost every day on 𝕏: **[follow @RitOnchain](https://x.com/intent/follow?screen_name=RitOnchain)**. Learn the maths behind AI and quant in 3D at **[hft.md](https://hft.md)** · Claude Code tools at **[quants.md](https://quants.md)**

{NAV.format(r=r)}

{FOLLOW}

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Last verified {VERIFIED} · Found a change? [Open an issue]({GH}/issues/new/choose)</sub>
"""

def write(path, text, out):
    out[path] = text.rstrip() + "\n"

# --------------------------------------------------------------------------- provider tables

VAGUE = re.compile(r"(?i)^(not published|unspecified|see provider|none specified|credit-based|token-based|-|—)?\.?$")

def informative(x):
    return bool(x) and not VAGUE.match(x.strip()) and not x.lower().startswith("not published")

def whats_free(p):
    if informative(p["free_offer"]):
        return p["free_offer"]
    n = model_count(p["id"])
    if n:
        return f"{n} free model{'s' if n > 1 else ''}" + (", no card" if not p["card"] else "")
    return p["quota"] if informative(p["quota"]) else "Free tier (limits not published)"

def limits_of(p, wf):
    parts = [x for x in [p["rate_limit"], p["quota"]] if informative(x) and x != wf]
    return " · ".join(parts) or "Not published"

def provider_rows(ps, from_dir, compact=False):
    rows = []
    for p in ps:
        wf = whats_free(p); limits = limits_of(p, wf)
        if compact:
            rows.append([plink(p, from_dir), short(wf, 70), short(limits, 80), friction(p),
                         yn(p["openai_compatible"]), yn(p["anthropic"]), model_count(p["id"]) or "—"])
        else:
            rows.append([plink(p, from_dir), TIER_SHORT[p["tier"]], short(wf, 90), short(limits, 110),
                         friction(p), yn(p["openai_compatible"]), yn(p["anthropic"]), model_count(p["id"]) or "—",
                         f"[Get key]({p['key_url'] or p['website']})"])
    return rows

H_COMPACT = ["Provider", "What's free", "Limits", "Sign-up", "OpenAI API", "Anthropic API", "Free models"]
H_FULL = ["Provider", "Type", "What's free", "Limits", "Sign-up", "OpenAI API", "Anthropic API", "Free models", "Key"]

def legend():
    return ("<sub>**Sign-up:** 🔓 no account · ✉️ email/OAuth only · 📱 phone verification · 💳 card on file (usually not charged). "
            "**Anthropic API** = works with Claude Code directly. 🆕 = added this month.</sub>")

# --------------------------------------------------------------------------- provider pages

def snippet(p):
    chat = [m for m in API_MODELS if m["provider"] == p["id"] and m["type"] == "chat"]
    pref = ["gpt-oss-120b", "glm-4.7-flash", "deepseek-v4.1-flash", "qwen3.8-27b", "gemma-4-31b", "gemini-3.8-flash"]
    chat.sort(key=lambda m: next((i for i, k in enumerate(pref) if k in (m["id"] or "").lower()), len(pref)))
    mid = chat[0]["id"] if chat else "MODEL_ID"
    base = p["base_url"] or p["native_url"]
    env = re.sub(r"[^A-Z0-9]+", "_", p["id"].upper()) + "_API_KEY"
    parts = []
    if base and p["openai_compatible"]:
        parts.append(f"""### curl

```bash
export {env}="your-key"
curl {base.rstrip('/')}/chat/completions \\
  -H "Authorization: Bearer ${env}" \\
  -H "Content-Type: application/json" \\
  -d '{{"model": "{mid}", "messages": [{{"role": "user", "content": "Say hi in five words"}}]}}'
```

### Python (OpenAI SDK)

```python
import os
from openai import OpenAI  # pip install openai

client = OpenAI(base_url="{base}", api_key=os.environ["{env}"])
reply = client.chat.completions.create(
    model="{mid}",
    messages=[{{"role": "user", "content": "Say hi in five words"}}],
)
print(reply.choices[0].message.content)
```""")
    elif base:
        parts.append(f"This provider uses its own (non-OpenAI) API at `{base}`. See the [official docs]({p['website']}) for the request format, or put [LiteLLM](https://docs.litellm.ai) in front of it to get an OpenAI-compatible endpoint.")
    else:
        parts.append(f"The base URL is shown in the provider's console after sign-up: [{p['key_url'] or p['website']}]({p['key_url'] or p['website']}).")
    if p["anthropic_url"]:
        parts.append(f"""### Claude Code (native Anthropic endpoint)

```bash
export ANTHROPIC_BASE_URL="{p['anthropic_url']}"
export ANTHROPIC_AUTH_TOKEN="${env}"
export ANTHROPIC_MODEL="{mid}"
export ANTHROPIC_SMALL_FAST_MODEL="{mid}"
claude
```""")
    elif p["anthropic"]:
        parts.append("### Claude Code\n\nThis provider also documents an Anthropic-compatible (`/v1/messages`) endpoint: copy its URL from the provider's docs into `ANTHROPIC_BASE_URL`. Full walkthrough: [Claude Code with free models](../guides/claude-code-with-free-models.md).")
    else:
        parts.append("### Claude Code\n\nNo native Anthropic endpoint. Put a translation proxy in front of the OpenAI endpoint above: see [Claude Code with free models → Option B](../guides/claude-code-with-free-models.md#option-b-any-openai-compatible-provider-through-a-proxy).")
    return "\n\n".join(parts)

def norm(s):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\(.*?\)", "", s.lower()))

def provider_changes(p):
    key = norm(p["name"])[:8]
    return [c for c in CHANGES if norm(c["provider"])[:8] == key]

def provider_page(p, out):
    d = "providers"
    ms = [m for m in API_MODELS if m["provider"] == p["id"]]
    facts = [
        ["Type", TIER_LABEL[p["tier"]]],
        ["What's free", p["free_offer"] or "Free tier with the limits below"],
        ["Rate limit", p["rate_limit"]],
        ["Daily / monthly limit", p["quota"]],
        ["Sign-up", p["signup"]],
        ["Credit card", "Required (usually not charged)" if p["card"] else "Not required"],
        ["Phone verification", "Required" if p["phone"] else "Not required"],
        ["OpenAI-compatible base URL", f"`{p['base_url']}`" if p["base_url"] else "—"],
        ["Native base URL", f"`{p['native_url']}`" if p["native_url"] and p["native_url"] != p["base_url"] else "Same as above" if p["native_url"] else "—"],
        ["Anthropic-compatible URL", f"`{p['anthropic_url']}`" if p["anthropic_url"] else ("Yes (see provider docs)" if p["anthropic"] else "—")],
        ["Extra setup", p["extra_setup"] or "None"],
        ["Website", f"[{p['website']}]({p['website']})"],
        ["Get an API key", f"[{p['key_url'] or p['website']}]({p['key_url'] or p['website']})"],
        ["Last verified", p["verified"]],
    ]
    s = [header(d), f"# {p['name']}{' 🆕' if p.get('new') else ''}\n"]
    s.append(f"![{TIER_LABEL[p['tier']]}](https://img.shields.io/badge/{urllib.parse.quote(TIER_LABEL[p['tier']][2:])}-{ORANGE}?style=flat-square) "
             f"![signup](https://img.shields.io/badge/sign--up-{urllib.parse.quote(friction(p)[2:].strip())}-1F1E1D?style=flat-square) "
             f"![models](https://img.shields.io/badge/free_models-{len(ms)}-{ORANGE}?style=flat-square)\n")
    s.append(f"> {p['free_offer'] or p['quota'] or 'Free access with limits.'}\n")
    if p["notes"]:
        s.append(p["notes"] + "\n")
    if p["flags"]:
        s.append("> [!WARNING]\n" + "\n".join(f"> - {FLAG_TEXT.get(f, f)}" for f in p["flags"]) + "\n")
    s.append("## At a glance\n\n" + table(["", ""], facts) + "\n")
    if ms:
        s.append(f"## Free models ({len(ms)})\n\n" + table(["Model", "Model ID (send this)", "Type", "Context", "Vision"],
                 [[m["name"], f"`{m['id']}`" if m["id"] else "—", m["type"], ctx(m["context"]), yn(m["vision"])] for m in ms]) + "\n")
    s.append("## Quick start\n\n" + snippet(p) + "\n")
    ch = provider_changes(p)
    if ch:
        s.append("## Recent changes\n\n" + table(["Date", "Change", "Details"], [[c["date"], c["change"], short(c["details"], 160)] for c in ch[:8]]) + "\n")
    if p.get("verification"):
        s.append(f"## Verification notes\n\n{p['verification']}\n")
    s.append(ask_claude(f"I want to use the free tier of {p['name']} ({p['website']}). Base URL: {p['base_url'] or 'see docs'}. "
                        f"Walk me through getting a key, making my first call in Python, and staying inside the free limits "
                        f"({p['rate_limit']}; {p['quota']}). Also suggest 2 fallback providers from https://github.com/{REPO}.",
                        "Ask_Claude_to_set_it_up"))
    write(f"providers/{p['id']}.md", "\n".join(s) + footer(d), out)

# --------------------------------------------------------------------------- index pages

def providers_index(out):
    d = "providers"
    s = [header(d), f"# 🔑 All {C['providers']} free AI API providers\n",
         f"Every provider in this list gives you **free API access** today: a permanent free tier, credits that renew, or a one-time trial. "
         f"{C['nocard']} of them need **no credit card**. Last verified **{VERIFIED}**.\n",
         "**Jump to:** " + " · ".join(f"[{TIER_LABEL[t]}](#{re.sub(r'[^a-z0-9 -]', '', TIER_LABEL[t].lower()).replace(' ', '-')})" for t in TIER_ORDER)
         + " · [By category](#by-category)\n", legend() + "\n"]
    for t in TIER_ORDER:
        ps = sorted([p for p in PROVIDERS if p["tier"] == t], key=sort_key)
        s.append(f"## {TIER_LABEL[t]}\n\n" + table(H_FULL, provider_rows(ps, d)) + "\n")
    s.append("""## By category

- [🟢 Permanent free tiers](permanent-free.md) · [🔁 Renewable credits](renewable-credits.md) · [🎁 One-time trials](trial-credits.md)
- [🤖 Anthropic-compatible (Claude Code ready)](anthropic-compatible.md)
- [🔓 No sign-up / no card at all](no-card.md)
- [🇨🇳 China platforms & phone-verified](china-and-phone-verified.md)
- [🪦 Providers whose free tier ended](../changelog/graveyard.md)
""")
    write("providers/README.md", "\n".join(s) + footer(d), out)

    for t in TIER_ORDER:
        ps = sorted([p for p in PROVIDERS if p["tier"] == t], key=sort_key)
        intro = {
            "permanent": "Ongoing free access with rate limits. Quotas reset per minute, day or month and **never run out for good**. Start here.",
            "renewable": "A free allowance of credits or tokens that **refills** every day, week or month.",
            "trial": "A **one-time** credit or token grant for new accounts. Great for testing a big model; not for production.",
        }[t]
        body = [header(d), f"# {TIER_LABEL[t]} ({len(ps)})\n", intro + "\n", legend() + "\n", table(H_FULL, provider_rows(ps, d)), ""]
        for p in ps:
            body.append(f"### {plink(p, d)}\n\n{short(p['notes'] or p['free_offer'], 400)}\n\n"
                        f"`{p['base_url'] or p['native_url'] or 'base URL in console'}` · {friction(p)} · [Get key]({p['key_url'] or p['website']})\n")
        write(f"providers/{TIER_PAGE[t]}", "\n".join(body) + footer(d), out)

    ps = sorted([p for p in PROVIDERS if p["anthropic"]], key=sort_key)
    rows = [[plink(p, d), f"`{p['anthropic_url']}`" if p["anthropic_url"] else "In provider docs", TIER_SHORT[p["tier"]], friction(p), short(whats_free(p), 80)] for p in ps]
    write("providers/anthropic-compatible.md", header(d) + f"# 🤖 Anthropic-compatible free providers ({len(ps)})\n\n"
          "These providers speak the **Anthropic Messages API** (`/v1/messages`), so **Claude Code** and the Anthropic SDK can call them directly. "
          "Set `ANTHROPIC_BASE_URL` to the URL below. Full setup: [Claude Code with free models](../guides/claude-code-with-free-models.md).\n\n"
          + table(["Provider", "Anthropic base URL", "Type", "Sign-up", "Free allowance"], rows)
          + "\n\n> [!NOTE]\n> Local runners also work with no internet: **Ollama** and **LM Studio** expose Anthropic-compatible endpoints. See [Local & self-hosted](../local/README.md).\n"
          + footer(d), out)

    ps = sorted([p for p in PROVIDERS if not p["card"] and not p["phone"]], key=sort_key)
    write("providers/no-card.md", header(d) + f"# 🔓 Free AI APIs with no card and no phone ({len(ps)})\n\n"
          "Email (or Google/GitHub sign-in) is all you need. Providers marked 🔓 need **no account at all**.\n\n" + legend() + "\n\n"
          + table(H_FULL, provider_rows(ps, d)) + footer(d), out)

    ps = sorted([p for p in PROVIDERS if is_china(p)], key=sort_key)
    write("providers/china-and-phone-verified.md", header(d) + f"# 🇨🇳 China platforms & phone-verified providers ({len(ps)})\n\n"
          "These need **phone verification** (often a mainland-China number) or run on China-region platforms. Many of them are "
          "generous, but sign-up can be hard from outside China. ModelScope, SiliconFlow (.cn), Zhipu BigModel and Volcengine usually need real-name verification.\n\n"
          + legend() + "\n\n" + table(H_FULL, provider_rows(ps, d)) + footer(d), out)

    for p in PROVIDERS:
        provider_page(p, out)

# --------------------------------------------------------------------------- models

def families():
    fam = collections.defaultdict(lambda: {"names": set(), "providers": set(), "ctx": 0, "vision": False, "type": "chat"})
    for m in API_MODELS:
        f = fam[m["family"] or m["name"].lower()]
        f["names"].add(m["name"]); f["providers"].add(m["provider"]); f["ctx"] = max(f["ctx"], m["context"] or 0)
        f["vision"] |= m["vision"]; f["type"] = m["type"]
    return fam

def pretty_family(key, f):
    names = sorted(f["names"], key=lambda n: (len(n), n))
    return re.sub(r"\s*\((free|uncensored|gguf)\)\s*", " ", names[0], flags=re.I).strip()

def models_pages(out):
    d = "models"
    fam = families()
    multi = sorted([(k, f) for k, f in fam.items() if len(f["providers"]) >= 2], key=lambda kv: (-len(kv[1]["providers"]), kv[0]))
    rows = []
    for k, f in multi:
        provs = sorted(f["providers"], key=lambda i: BYID[i]["name"].lower())
        rows.append([f"**{pretty_family(k, f)}**", f["type"], len(provs), ", ".join(plink(BYID[i], d) for i in provs), ctx(f["ctx"]), yn(f["vision"])])
    write("models/multi-provider.md", header(d) + f"# 🔁 Free models you can get from many providers ({len(multi)})\n\n"
          "The same open model is often free on several hosts. Use this page to build **failover**: when one host rate-limits you, "
          "send the same prompt to the next. See [Failover & rate limits](../guides/failover-and-rate-limits.md).\n\n"
          + table(["Model", "Type", "# free hosts", "Free on", "Max context", "Vision"], rows) + footer(d), out)

    s = [header(d), f"# 🧠 Every free model ({C['models']})\n",
         f"{C['models']} free model routes across {C['providers']} providers ({C['families']} distinct models). Sorted by how many providers offer them free.\n",
         "**Browse by type:** [💬 Chat & reasoning](#-chat--reasoning) · [👁️ Vision](vision.md) · [🔢 Embeddings & rerank](embeddings.md) · "
         "[🎙️ Speech & audio](speech-and-audio.md) · [🎨 Image & video](image-and-video.md) · [🔁 On many providers](multi-provider.md)\n"]
    by_fam = sorted(fam.items(), key=lambda kv: (-len(kv[1]["providers"]), pretty_family(*kv).lower()))
    rows = []
    for k, f in by_fam:
        if f["type"] != "chat":
            continue
        ids = sorted({m["id"] for m in API_MODELS if (m["family"] or m["name"].lower()) == k and m["id"]}, key=lambda i: (len(i), i))
        provs = sorted(f["providers"], key=lambda i: BYID[i]["name"].lower())
        rows.append([f"**{pretty_family(k, f)}**", f"`{ids[0]}`" if ids else "—", ctx(f["ctx"]), yn(f["vision"]), ", ".join(plink(BYID[i], d) for i in provs)])
    s.append(f"## 💬 Chat & reasoning\n\n<sub>The model ID shown is one example; each provider may use a slightly different ID. Open the provider page for the exact ID.</sub>\n\n"
             + table(["Model", "Example ID", "Context", "Vision", "Free on"], rows))
    write("models/README.md", "\n".join(s) + footer(d), out)

    def typed(fname, title, intro, pred):
        ms = sorted([m for m in API_MODELS if pred(m)], key=lambda m: (m["name"].lower(), BYID[m["provider"]]["name"]))
        rows = [[m["name"], f"`{m['id']}`" if m["id"] else "—", m["type"], ctx(m["context"]), plink(BYID[m["provider"]], d)] for m in ms]
        write(f"models/{fname}", header(d) + f"# {title} ({len(ms)})\n\n{intro}\n\n" + table(["Model", "Model ID", "Type", "Context", "Provider"], rows) + footer(d), out)

    typed("vision.md", "👁️ Free vision models", "Chat models that accept **images** as input.", lambda m: m["vision"])
    typed("embeddings.md", "🔢 Free embedding & rerank models", "For RAG, search and clustering. Also see [Voyage AI](../providers/voyage-ai.md), [Jina AI](../providers/jina-ai.md) and [Mixedbread](../providers/mixedbread.md).", lambda m: m["type"] in ("embedding", "rerank"))
    typed("speech-and-audio.md", "🎙️ Free speech & audio models", "Transcription (speech-to-text), text-to-speech and audio models.", lambda m: m["type"] in ("transcription", "speech", "audio"))
    typed("image-and-video.md", "🎨 Free image & video models", "Image generation, video generation and OCR.", lambda m: m["type"] in ("image", "video", "ocr", "moderation"))

# --------------------------------------------------------------------------- local, tools, changelog

def local_page(out):
    d = "local"
    rows = [[f"[{t['name']}]({t['website']})", t["type"], short(t["highlights"], 90), f"`{t['local_url']}`" if t["local_url"] else "—", t["openai_compatible"], short(t["requirements"], 70)] for t in LOCAL]
    lm = collections.defaultdict(list)
    for m in LOCAL_MODELS:
        lm[m["provider"]].append(m)
    mrows = [[LOCALID[k]["name"], ", ".join(f"`{m['id']}`" for m in v)] for k, v in lm.items()]
    write("local/README.md", header(d) + f"""# 💻 Local & self-hosted: unlimited and private ({len(LOCAL)} tools)

No rate limits, no sign-up, nothing leaves your computer. Your hardware is the only limit. Every tool below exposes an
**OpenAI-compatible** server on `localhost`, so any code from this repo works by changing the base URL.

{table(["Tool", "Type", "Highlights", "Local base URL", "OpenAI API", "Needs"], rows)}

## Popular models to pull

{table(["Tool", "Models listed"], mrows)}

## 60-second start with Ollama

```bash
# macOS / Linux / Windows: https://ollama.com/download
ollama pull gpt-oss:20b
curl http://localhost:11434/v1/chat/completions \\
  -H "Content-Type: application/json" \\
  -d '{{"model": "gpt-oss:20b", "messages": [{{"role": "user", "content": "hello"}}]}}'
```

**Claude Code, fully offline:** Ollama and LM Studio both serve an Anthropic-compatible endpoint, so
`ANTHROPIC_BASE_URL=http://localhost:11434 ANTHROPIC_AUTH_TOKEN=ollama ANTHROPIC_MODEL=gpt-oss:20b claude` works. Details in
[Claude Code with free models](../guides/claude-code-with-free-models.md#option-c-fully-local-and-offline).

**How much hardware?** Rough rule: a 4-bit model needs about **0.6 GB of (V)RAM per billion parameters**. 8B ≈ 5 GB, 20B ≈ 12-14 GB, 70B ≈ 40 GB+.
""" + footer(d), out)

def tools_page(out):
    d = "tools"
    groups = collections.defaultdict(list)
    for t in CODING:
        groups[t["category"]].append(t)
    parts = [header(d), f"# 🛠️ Use free models in your tools ({len(CODING)})\n",
             "Almost every tool takes the same three things: **base URL**, **API key**, **model ID**. All three are on each [provider page](../providers/README.md).\n"]
    for g, ts in groups.items():
        parts.append(f"## {g}\n")
        for t in ts:
            parts.append(f"### [{t['name']}]({t['website']}) · {t['kind']}\n\n{t['how']}\n\n```text\n{t['config']}\n```\n")
    write("tools/coding-tools.md", "\n".join(parts) + footer(d), out)

def changelog_pages(out):
    d = "changelog"
    icon = {"New free provider": "🆕", "Free models added": "➕", "Models no longer free": "➖", "Free tier ended": "🪦", "Free again": "♻️"}
    rows = [[c["date"], f"{icon.get(c['change'], '•')} {c['change']}", c["provider"], short(c["models"], 120), short(c["details"], 200)] for c in CHANGES]
    write("changelog/free-tier-changes.md", header(d) + f"# 📜 Free tier changes ({len(CHANGES)})\n\nEvery free model or provider that was added, removed or changed, newest first.\n\n"
          "<sub>🆕 new free provider · ➕ free models added · ➖ models no longer free · 🪦 free tier ended · ♻️ free again</sub>\n\n"
          + table(["Date", "Change", "Provider", "Models", "Details"], rows) + footer(d), out)
    rows = [[f"**{e['name']}**", e["ended"], short(e["details"], 220), f"[site]({e['website']})" if e["website"] else "—"] for e in ENDED]
    write("changelog/graveyard.md", header(d) + f"# 🪦 The free-tier graveyard ({len(ENDED)})\n\n"
          "Free tiers that are **gone**. Kept here so you stop finding them in old blog posts, and so you can see how fast \"free\" changes. "
          "If one comes back, it moves back to the [provider list](../providers/README.md).\n\n"
          + table(["Provider", "Ended", "What happened", "Link"], rows) + footer(d), out)

# --------------------------------------------------------------------------- README

def readme(out):
    tpl = (ROOT / "README.template.md").read_text()
    perm = sorted([p for p in PROVIDERS if p["tier"] == "permanent"], key=sort_key)
    ren = sorted([p for p in PROVIDERS if p["tier"] == "renewable"], key=sort_key)
    tri = sorted([p for p in PROVIDERS if p["tier"] == "trial"], key=sort_key)
    name_to = {norm(p["name"])[:8]: p for p in PROVIDERS}
    pick_rows = []
    for pk in PICKS:
        p = name_to.get(norm(pk["provider"])[:8])
        who = plink(p) if p else (f"[{pk['provider']}](local/README.md)")
        pick_rows.append([f"**{pk['need']}**", who, pk["signup"], short(pk["models"], 70)])
    fam = families()
    top = sorted(fam.items(), key=lambda kv: -len(kv[1]["providers"]))[:12]
    top_rows = [[f"**{pretty_family(k, f)}**", len(f["providers"]), ctx(f["ctx"]), yn(f["vision"])] for k, f in top]
    anth = sorted([p for p in PROVIDERS if p["anthropic_url"]], key=sort_key)
    anth_rows = [[plink(p), f"`{p['anthropic_url']}`", short(limits_of(p, ""), 70)] for p in anth]
    new = [p for p in PROVIDERS if p.get("new")]
    grave = ", ".join(f"**{e['name']}** ({e['ended'][:10]})" for e in ENDED[:6])
    local = " · ".join(f"[{t['name']}]({t['website']})" for t in LOCAL)
    repl = {
        "{{COUNT_PROVIDERS}}": C["providers"], "{{COUNT_MODELS}}": C["models"], "{{COUNT_FAMILIES}}": C["families"],
        "{{COUNT_PERMANENT}}": C["permanent"], "{{COUNT_RENEWABLE}}": C["renewable"], "{{COUNT_TRIAL}}": C["trial"],
        "{{COUNT_NOCARD}}": C["nocard"], "{{COUNT_ANTHROPIC}}": C["anthropic"], "{{COUNT_LOCAL}}": C["local"],
        "{{COUNT_ENDED}}": C["ended"], "{{COUNT_CHANGES}}": C["changes"], "{{COUNT_NEW}}": C["new"], "{{VERIFIED}}": VERIFIED, "{{VERIFIED_BADGE}}": VERIFIED.replace("-", "--"),
        "{{TABLE_PICKS}}": table(["If you want…", "Use", "Sign-up", "Free models"], pick_rows),
        "{{TABLE_PERMANENT}}": table(H_COMPACT, provider_rows(perm, "", True)),
        "{{TABLE_RENEWABLE}}": table(H_COMPACT, provider_rows(ren, "", True)),
        "{{TABLE_TRIAL}}": table(H_COMPACT, provider_rows(tri, "", True)),
        "{{TABLE_TOP_MODELS}}": table(["Model", "# free providers", "Max context", "Vision"], top_rows),
        "{{TABLE_ANTHROPIC}}": table(["Provider", "ANTHROPIC_BASE_URL", "Free limits"], anth_rows),
        "{{LIST_NEW}}": " · ".join(f"[{p['name']}](providers/{p['id']}.md)" for p in new),
        "{{MAX_HOSTS}}": max(len(f["providers"]) for f in fam.values()),
        "{{ASK_CLAUDE_README}}": ask_claude(
            f"I just found https://github.com/{REPO} , a verified list of {C['providers']} free AI API providers. "
            "Ask me 3 quick questions one at a time (what I'm building, my country, whether I can add a card or verify a phone). "
            "Then pick my best 3 free providers from that list with a failover order, tell me exactly where to get each key, "
            "and give me one Python file that calls them with automatic fallback on HTTP 429.", "Ask_Claude:_build_my_free_AI_stack"),
        "{{LIST_GRAVE}}": grave, "{{LIST_LOCAL}}": local, "{{LEGEND}}": legend(), "{{FOOTER}}": footer("").strip(),
    }
    for k, v in repl.items():
        tpl = tpl.replace(k, str(v))
    left = re.findall(r"\{\{[A-Z_]+\}\}", tpl)
    if left:
        sys.exit(f"unfilled placeholders in README.template.md: {left}")
    write("README.md", tpl, out)

# --------------------------------------------------------------------------- hand-written pages

HAND = ["guides/*.md", "examples/README.md", "CONTRIBUTING.md"]

def hand_pages(out):
    """Refresh the shared nav + footer blocks inside hand-written pages, leave the rest untouched."""
    for pattern in HAND:
        for f in sorted(ROOT.glob(pattern)):
            rp = str(f.relative_to(ROOT)); d = str(f.parent.relative_to(ROOT)).replace(".", "")
            t = f.read_text()
            t = re.sub(r"<!-- nav -->.*?<!-- /nav -->", lambda m: "<!-- nav -->\n" + header(d).strip() + "\n<!-- /nav -->", t, flags=re.S)
            t = re.sub(r"<!-- footer -->.*?<!-- /footer -->", lambda m: "<!-- footer -->" + footer(d).rstrip() + "\n<!-- /footer -->", t, flags=re.S)
            write(rp, t, out)

# --------------------------------------------------------------------------- main

def main():
    out = {}
    providers_index(out); models_pages(out); local_page(out); tools_page(out); changelog_pages(out); readme(out); hand_pages(out)
    if "--check" in sys.argv:
        stale = [p for p, t in out.items() if not (ROOT / p).exists() or (ROOT / p).read_text() != t]
        gen_dirs = ["providers", "models", "local", "changelog"]
        orphans = [str(f.relative_to(ROOT)) for d in gen_dirs for f in (ROOT / d).glob("*.md") if str(f.relative_to(ROOT)) not in out]
        if stale or orphans:
            print("Out of date (run python scripts/build.py):", *stale, *orphans, sep="\n  ")
            sys.exit(1)
        print(f"OK: {len(out)} generated files up to date")
        return
    for d in ["providers", "models", "local", "changelog"]:
        for f in (ROOT / d).glob("*.md"):
            if str(f.relative_to(ROOT)) not in out:
                f.unlink()
    for p, t in out.items():
        f = ROOT / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(t)
    print(f"Built {len(out)} files: {C['providers']} providers, {C['models']} free models, {C['families']} model families")

if __name__ == "__main__":
    main()
