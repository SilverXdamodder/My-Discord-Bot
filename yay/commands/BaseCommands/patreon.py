import discord
from discord import app_commands
from discord.ext import commands

class Patreon(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="patreon",
        description="Shows the Patreon page link."
    )
    async def patreon(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            "The Patreon page can be found here: https://patreon.com/iiDk"
        )

async def setup(bot: commands.Bot):
    await bot.add_cog(Patreon(bot))
import discord
from discord import app_commands
from discord.ext import commands

class Patreon(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="patreon",
        description="Shows the Patreon page link."
    )
    async def patreon(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            "The Patreon page can be found here: https://patreon.com/iiDk"
        )

async def setup(bot: commands.Bot):
    await bot.add_cog(Patreon(bot))
