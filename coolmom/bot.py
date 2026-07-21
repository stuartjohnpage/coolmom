import logging
import random

import discord
from discord import app_commands
from discord.ext import commands, tasks

from . import config, lines
from .store import CalloutStore

logger = logging.getLogger("coolmom")


def general_channel(guild: discord.Guild) -> discord.TextChannel | None:
    """The channel mom posts in: GENERAL_CHANNEL by name, else system channel."""
    for channel in guild.text_channels:
        if channel.name == config.GENERAL_CHANNEL:
            return channel
    return guild.system_channel


def random_human(guild: discord.Guild) -> discord.Member | None:
    humans = [m for m in guild.members if not m.bot]
    return random.choice(humans) if humans else None


def create_bot() -> commands.Bot:
    intents = discord.Intents.default()
    # Privileged: enable "Server Members Intent" on the Bot page of the
    # Discord developer portal or the bot will fail to start.
    intents.members = True
    bot = commands.Bot(command_prefix="!", intents=intents)
    store = CalloutStore(config.CALLOUTS_FILE)

    async def post_motivation(guild: discord.Guild) -> None:
        channel = general_channel(guild)
        if channel is None:
            logger.warning("No #%s or system channel in %s", config.GENERAL_CHANNEL, guild)
            return
        # Sometimes mom has a specific child in mind.
        if store.callouts and random.random() < config.CALLOUT_CHANCE:
            user_id, line = store.random_callout()
            member = guild.get_member(user_id)
            if member is not None:
                await channel.send(lines.callout(member.mention, line))
                return
        member = random_human(guild) if config.TAG_MEMBERS else None
        await channel.send(lines.motivation(member.mention if member else None))

    @tasks.loop(minutes=config.MOTIVATION_INTERVAL or 1)
    async def motivation_loop() -> None:
        # Skip the fire-on-start iteration so every deploy/restart doesn't
        # immediately post; first real post lands one interval after boot.
        if motivation_loop.current_loop == 0:
            return
        for guild in bot.guilds:
            await post_motivation(guild)

    @bot.event
    async def on_ready() -> None:
        logger.info("Logged in as %s (%s guilds)", bot.user, len(bot.guilds))
        if config.SYNC_COMMANDS:
            synced = await bot.tree.sync()
            logger.info("Synced %d slash commands", len(synced))
        if config.MOTIVATION_INTERVAL > 0 and not motivation_loop.is_running():
            motivation_loop.start()

    @bot.event
    async def on_member_join(member: discord.Member) -> None:
        channel = general_channel(member.guild)
        if channel is not None:
            await channel.send(lines.join(member.mention))

    @bot.event
    async def on_member_remove(member: discord.Member) -> None:
        channel = general_channel(member.guild)
        if channel is not None:
            await channel.send(lines.leave(member.display_name))

    @bot.tree.command(description="Mom has something motivational to say right now")
    @app_commands.describe(member="Aim the motivation at someone specific")
    async def motivate(
        interaction: discord.Interaction, member: discord.Member | None = None
    ) -> None:
        await interaction.response.send_message(
            lines.motivation(member.mention if member else None)
        )

    callout_group = app_commands.Group(
        name="callout", description="Manage mom's personalized reminders"
    )

    @callout_group.command(name="add", description="Teach mom a line for a member")
    @app_commands.describe(member="Who it's for", line="What mom should tell them")
    async def callout_add(
        interaction: discord.Interaction, member: discord.Member, line: str
    ) -> None:
        store.add(member.id, line)
        await interaction.response.send_message(
            f"Noted. {member.display_name} has {len(store.lines_for(member.id))} "
            "line(s) now. Mommy never forgets.",
            ephemeral=True,
        )

    @callout_group.command(name="remove", description="Make mom forget a member's lines")
    async def callout_remove(
        interaction: discord.Interaction, member: discord.Member
    ) -> None:
        if store.remove(member.id):
            msg = f"Fine. {member.display_name} is off the list. For now."
        else:
            msg = f"{member.display_name} wasn't on the list, sweetie."
        await interaction.response.send_message(msg, ephemeral=True)

    @callout_group.command(name="list", description="See who mom is keeping an eye on")
    async def callout_list(interaction: discord.Interaction) -> None:
        if not store.callouts:
            await interaction.response.send_message(
                "Nobody's on the list. Everyone's behaving. Suspicious.", ephemeral=True
            )
            return
        rows = []
        for user_id in store.all_ids():
            member = interaction.guild.get_member(user_id) if interaction.guild else None
            name = member.display_name if member else f"<{user_id}>"
            for line in store.lines_for(user_id):
                rows.append(f"- **{name}**: {line}")
        await interaction.response.send_message("\n".join(rows), ephemeral=True)

    @callout_group.command(name="fire", description="Have mom deliver someone's line right now")
    async def callout_fire(
        interaction: discord.Interaction, member: discord.Member
    ) -> None:
        member_lines = store.lines_for(member.id)
        if not member_lines:
            await interaction.response.send_message(
                f"I have nothing prepared for {member.display_name}. "
                "Add a line with /callout add.",
                ephemeral=True,
            )
            return
        await interaction.response.send_message(
            lines.callout(member.mention, random.choice(member_lines))
        )

    bot.tree.add_command(callout_group)
    return bot
