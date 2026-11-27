import discord
from discord import app_commands
from discord.ext import commands

class MemberCount(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="membercount", description="Shows the current number of members in the server.")
    async def membercount(self, interaction: discord.Interaction):
        member_count = interaction.guild.member_count
        await interaction.response.send_message(f"👥 Members: **{member_count}**")

async def setup(bot: commands.Bot):
    await bot.add_cog(MemberCount(bot))
