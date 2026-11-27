import discord
from discord import app_commands
from discord.ext import commands
import random


ALLOWED_CHANNEL_ID = 1170550524110721176
FULL_GAY_ROLE_ID = 1213700257989267567

class HowGay(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="howgay",
        description="Just a command to see how gay you are 😄"
    )
    async def howgay(self, interaction: discord.Interaction):
        if interaction.channel.id != ALLOWED_CHANNEL_ID:
            await interaction.response.send_message(
                f"The /howgay command is only allowed in <#{ALLOWED_CHANNEL_ID}>",
                ephemeral=True
            )
            return

        gaymeter = random.randint(1, 100)
        await interaction.response.send_message(f"🏳️‍🌈 You are {gaymeter}% gay")

        # If 100%, give the role
        if gaymeter == 100:
            guild = interaction.guild
            role = guild.get_role(FULL_GAY_ROLE_ID)
            if role:
                await interaction.user.add_roles(role)
