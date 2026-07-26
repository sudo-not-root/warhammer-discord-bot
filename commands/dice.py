"""Dice rolling commands for the Warhammer Discord bot."""

import random
import re

import discord
from discord import app_commands
from discord.ext import commands


# Supports:
# d100
# 2d100
# d6
# 4d6
# d100+20
# d100-10
# 2d10+5
DICE_PATTERN = re.compile(
    r"^(?:(?P<count>\d+))?d(?P<sides>\d+)(?P<modifier>[+-]\d+)?$",
    re.IGNORECASE,
)


class DiceCommands(commands.Cog):
    """Commands for rolling dice."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="dice",
        description="Roll dice (examples: d100, 2d10, 4d6+2).",
    )
    @app_commands.describe(
        roll="Examples: d100, 2d10, d100+20, 4d6+2",
    )
    async def dice(
        self,
        interaction: discord.Interaction,
        roll: str,
    ):
        """Roll dice."""

        roll = roll.replace(" ", "").lower()

        match = DICE_PATTERN.fullmatch(roll)

        if not match:
            await interaction.response.send_message(
                (
                    "❌ Invalid dice format.\n\n"
                    "**Examples:**\n"
                    "`d100`\n"
                    "`2d100`\n"
                    "`d10`\n"
                    "`4d6`\n"
                    "`d100+20`\n"
                    "`2d10+5`"
                ),
                ephemeral=True,
            )
            return

        count = int(match.group("count") or 1)
        sides = int(match.group("sides"))
        modifier = int(match.group("modifier") or 0)

        if count < 1 or count > 100:
            await interaction.response.send_message(
                "You can roll between **1** and **100** dice.",
                ephemeral=True,
            )
            return

        if sides < 2 or sides > 1000:
            await interaction.response.send_message(
                "Dice must have between **2** and **1000** sides.",
                ephemeral=True,
            )
            return

        rolls = [random.randint(1, sides) for _ in range(count)]

        subtotal = sum(rolls)
        total = subtotal + modifier

        if modifier > 0:
            calculation = f"{subtotal} + {modifier}"
        elif modifier < 0:
            calculation = f"{subtotal} - {abs(modifier)}"
        else:
            calculation = str(subtotal)

        embed = discord.Embed(
            title="🎲 Dice Roll",
            description=f"**{interaction.user.display_name}** rolled `{roll}`",
            color=discord.Color.dark_gold(),
        )

        embed.add_field(
            name="Dice",
            value=", ".join(str(r) for r in rolls),
            inline=False,
        )

        embed.add_field(
            name="Calculation",
            value=calculation,
            inline=True,
        )

        embed.add_field(
            name="Total",
            value=f"**{total}**",
            inline=True,
        )

        embed.set_footer(
            text="Warhammer Campaign Bot"
        )

        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    """Load the dice commands."""
    await bot.add_cog(DiceCommands(bot))