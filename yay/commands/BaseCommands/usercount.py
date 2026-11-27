import discord
from discord import app_commands
from discord.ext import commands
import requests

class UserCount(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="usercount",
        description="Shows the current number of Menu users."
    )
    async def usercount(self, interaction: discord.Interaction):
        url = "https://iidk.online/usercount"
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()
            await interaction.response.send_message(f"Menu users: {data.get('users', 'Unknown')}")
        except requests.exceptions.Timeout:
            await interaction.response.send_message("⏱ Request timed out")
        except requests.exceptions.RequestException:
            await interaction.response.send_message("❌ Unable to fetch menu user count")

async def setup(bot: commands.Bot):
    await bot.add_cog(UserCount(bot))
