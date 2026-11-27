import discord
from discord import app_commands
from discord.ext import commands

class FAQ(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="faq",
        description="Shows the FAQ channel link."
    )
    async def faq(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            "Please read the frequently asked questions before continuing: <#1209184097012817940>"
        )

async def setup(bot: commands.Bot):
    await bot.add_cog(FAQ(bot))
