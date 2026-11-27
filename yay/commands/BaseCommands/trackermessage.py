import discord
from discord import app_commands
from discord.ext import commands

class Tracker(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="tracker",
        description="Shows the tracker Patreon link."
    )
    async def tracker(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            "To get the tracker, subscribe to the Patreon: <https://patreon.com/iiDk>"
        )

async def setup(bot: commands.Bot):
    await bot.add_cog(Tracker(bot))
