# coolmom

> "I'm not like a regular bot. I'm a cool bot."

A mean-girl-mom Discord bot for coworking servers. She announces arrivals and departures, posts periodic aggressively-supportive motivation, and delivers personalized reminders to members who need them (Melissa, get off Twitter).

## Features

- Sassy join/leave announcements in `#general`
- Periodic mean-girl-mom motivation posts, tagging a random member
- Personalized call-outs: teach mom a line for a member with `/callout add`, and she'll work it into the rotation (or deliver it on demand with `/callout fire`)
- `/motivate [member]` for when someone needs it *right now*

## Commands

| Command | What it does |
|---|---|
| `/motivate [member]` | Post a motivation line now, optionally aimed at someone |
| `/callout add <member> <line>` | Teach mom a line for a member |
| `/callout remove <member>` | Make mom forget a member's lines |
| `/callout list` | See who's on the list (ephemeral) |
| `/callout fire <member>` | Deliver one of a member's lines right now |

## Requirements

- A server (any always-on machine)
- [Docker](https://docs.docker.com/get-docker/) and [Docker Compose](https://docs.docker.com/compose/install/)
- A Discord bot token (see below)

## Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/stuartjohnpage/coolmom.git
cd coolmom
```

### 2. Configure

```bash
cp .env.example .env
```

Edit `.env` and add your bot token:

```
DISCORD_TOKEN=your-bot-token-here
```

### 3. Start the bot

```bash
docker compose up -d
```

## Creating a Discord Bot

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) and create a new application.
2. On the **Bot** page, create a bot and copy its token into `.env`.
3. **Important:** on the same Bot page, enable the **Server Members Intent** (privileged). The join/leave announcements and member tagging need it, and the bot will not start without it.
4. On **OAuth2 → URL Generator**, check `bot` + `applications.commands` scopes and the `Send Messages` permission, then invite the bot with the generated URL.

## Configuration

All settings live in `.env` (see `.env.example`):

| Variable | Default | What it does |
|---|---|---|
| `DISCORD_TOKEN` | — | Bot token (required) |
| `GENERAL_CHANNEL` | `general` | Channel mom posts in; falls back to the system channel |
| `MOTIVATION_INTERVAL` | `240` | Minutes between periodic posts; `0` disables |
| `CALLOUT_CHANCE` | `0.25` | Chance a periodic post is a call-out instead of generic motivation |
| `TAG_MEMBERS` | `true` | Tag a random member in periodic posts |
| `CALLOUTS_FILE` | `./data/callouts.json` | Where call-out lines are stored |
| `LOG_FILE` | `./logs/coolmom.log` | Rotating log file |
| `SYNC_COMMANDS` | `true` | Sync slash commands on startup |

Call-out lines live in `data/callouts.json`, which is volume-mounted and gitignored — your server's inside jokes stay on your server.

## Development

```bash
pip install -r requirements-dev.txt
pytest
```

## Deploying next to soundbot

coolmom is designed to run as its own container beside [soundbot](https://github.com/stuartjohnpage/soundbot) on the same box: clone it into a sibling directory, give it its own `.env`, and `docker compose up -d`. Each bot keeps its own compose stack, so they update and restart independently.
