import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN: str = os.getenv("DISCORD_TOKEN", "")
# Text channel the bot posts in (name without the #). Falls back to the
# guild's system channel if no channel by this name exists.
GENERAL_CHANNEL: str = os.getenv("GENERAL_CHANNEL", "general")
# Minutes between periodic motivation posts. 0 disables the loop.
MOTIVATION_INTERVAL: float = float(os.getenv("MOTIVATION_INTERVAL", "240"))
# Chance (0.0-1.0) that a periodic post is a member call-out instead of
# generic motivation. Only applies when call-outs are configured.
CALLOUT_CHANCE: float = float(os.getenv("CALLOUT_CHANCE", "0.25"))
# Tag a random (non-bot) member in periodic motivation posts.
TAG_MEMBERS: bool = os.getenv("TAG_MEMBERS", "true").lower() == "true"
CALLOUTS_FILE: Path = Path(os.getenv("CALLOUTS_FILE", "./data/callouts.json"))
LOG_FILE: Path = Path(os.getenv("LOG_FILE", "./logs/coolmom.log"))
SYNC_COMMANDS: bool = os.getenv("SYNC_COMMANDS", "true").lower() == "true"
