"""Main startup file for the Warhammer Discord bot."""

import asyncio
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv


load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
TEST_GUILD_ID = os.getenv("TEST_GUILD_ID")

intents = discord.Intents.default()


class WarhammerBot(commands.Bot):
    """Main Discord bot class."""

    def __init__(self) -> None:
        super().__init__(
            command_prefix="!",
            intents=intents,
        )

    async def setup_hook(self) -> None:
        """Load command files and sync slash commands."""
        await self.load_extension("commands.dice")

        if TEST_GUILD_ID:
            guild = discord.Object(id=int(TEST_GUILD_ID))

            self.tree.copy_global_to(guild=guild)
            synced_commands = await self.tree.sync(guild=guild)

            print(
                f"Synced {len(synced_commands)} slash command(s) "
                f"to test server {TEST_GUILD_ID}."
            )
        else:
            synced_commands = await self.tree.sync()

            print(
                f"Synced {len(synced_commands)} global slash command(s)."
            )


bot = WarhammerBot()


@bot.event
async def on_ready() -> None:
    """Run when the bot successfully connects to Discord."""
    print(f"Logged in as {bot.user}")


async def main() -> None:
    """Validate configuration and start the bot."""
    if not TOKEN:
        raise RuntimeError(
            "DISCORD_TOKEN was not found. "
            "Make sure your .env file contains the bot token."
        )

    async with bot:
        await bot.start(TOKEN)


if __name__ == "__main__":
    asyncio.run(main())