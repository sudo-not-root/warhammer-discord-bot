import os

import discord
from discord.ext import commands
from dotenv import load_dotenv


load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
)


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user}")


@bot.tree.command(name="ping", description="Check whether the bot is online.")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        "The Warhammer bot is online!"
    )


if not TOKEN:
    raise RuntimeError(
        "DISCORD_TOKEN was not found. Create a .env file and add the token."
    )

bot.run(TOKEN)
