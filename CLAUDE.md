# CLAUDE.md — gbs_bot

> Last reviewed: 2026-03-24

## Project Overview

Discord bot for Forge of Empires Great Buildings (GBS). Provides slash commands for GB info, investment calculations, and level breakdowns. Written in Python using discord.py.

## Stack

- **Runtime:** Python 3, virtualenv at `venv/`
- **Main libraries:** discord.py ≥2.3.0, python-dotenv, flask
- **Entry point:** `bot.py`
- **Service:** `gbs-bot.service` (systemd, running as `ubuntu`)

## Key Files

| File | Purpose |
|------|---------|
| `bot.py` | Discord client, slash command handlers |
| `calculator.py` | GB investment/level calculations |
| `gb_data.py` | GB data loading and access |
| `interactive_features.py` | Discord UI views (buttons, selects) |
| `translations.py` | i18n helper (`translate_text`, `translate_gb_name`) |
| `gbs-3571d88.json` | GB data source (large, do not edit manually) |

## Environment

- Secrets in `.env` (not committed) — only `DISCORD_TOKEN` required
- Never install packages globally; always use `venv/bin/pip`

## Running Locally

```bash
source venv/bin/activate
python bot.py
```

## Service Management

```bash
# Restart after code changes
sudo systemctl restart gbs-bot.service

# Check logs
journalctl -u gbs-bot.service -f

# Status
systemctl status gbs-bot.service
```

**Never restart the service unless the change is tested and working.**

## Development Rules

- Branch from `main`, use `feat/`, `fix/`, `chore/` prefixes
- Conventional commits: `feat:`, `fix:`, `chore:`, `docs:`
- Use `gh pr create` — never push directly to main
- All text shown to users must go through `translate_text()` or `translate_gb_name()`
- Discord slash commands must be synced after adding/removing commands (`bot.tree.sync()`)
