# CLAUDE.md

This repo is **Awesome Free AI APIs**: a verified list of free AI API providers and models, by @RitOnchain.

## How it is built

- `data/*.json` is the source of truth. `scripts/build.py` generates `README.md` (from `README.template.md`), `providers/`, `models/`, `local/`, `changelog/` and `tools/coding-tools.md`.
- Never edit generated files by hand. Edit `data/` or `README.template.md`, then run:
  ```bash
  python scripts/validate.py && python scripts/build.py && python scripts/build.py --check
  ```
- Hand-written pages: `guides/`, `examples/`, `CONTRIBUTING.md` and root files. Their `<!-- nav -->` and `<!-- footer -->` blocks are refreshed by `build.py`; don't edit inside those blocks.
- `scripts/xlsx_to_json.py` imports the maintainer's master spreadsheet for a bulk refresh.

## Rules for data

- Only list a free offer that the provider's **own official page** states. Quote numbers exactly; set `verified` to today's date.
- **Never list resellers of closed models** (free GPT/Claude/Grok/Gemini from someone who doesn't own the model). `scripts/validate.py` enforces this.
- When a free tier ends, move the provider to `data/ended.json`, remove its models, and add an entry at the top of `data/changes.json`.
- Plain English, short sentences, no marketing language.

## Slash commands

`/find-free-model`, `/setup-provider`, `/compare`, `/verify-provider`, `/add-provider` in `.claude/commands/`.
