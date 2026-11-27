import discord
from discord.ext import commands
from discord import app_commands
import aiohttp
import asyncio
import time


VIRUSTOTAL_API_KEY = "297b3ac642263bdb00d00f35aecf8c5ad68ab635827b9e22ba21057de65870b0"


user_cooldowns = {}

class VirusCheck(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="virus-check",
        description="Upload a file and check it with VirusTotal"
    )
    @app_commands.describe(file="The file to scan")
    async def virus_check(self, interaction: discord.Interaction, file: discord.Attachment):
        user_id = interaction.user.id
        now = time.time()


        if user_id in user_cooldowns and now - user_cooldowns[user_id] < 60:
            remaining = 60 - int(now - user_cooldowns[user_id])
            await interaction.response.send_message(
                f"⏳ Please wait {remaining}s before using this command again.",
                ephemeral=True
            )
            return

        user_cooldowns[user_id] = now
        await interaction.response.defer()

        
        file_bytes = await file.read()

        async with aiohttp.ClientSession() as session:
            try:
                
                upload_url = "https://www.virustotal.com/api/v3/files"
                headers = {"x-apikey": VIRUSTOTAL_API_KEY}
                data = aiohttp.FormData()
                data.add_field("file", file_bytes, filename=file.filename)

                async with session.post(upload_url, headers=headers, data=data) as resp:
                    if resp.status != 200:
                        await interaction.followup.send(f"❌ Failed to upload file. Status: {resp.status}")
                        return

                    result = await resp.json()
                    analysis_id = result["data"]["id"]

                # Fetch analysis result
                analysis_url = f"https://www.virustotal.com/api/v3/analyses/{analysis_id}"
                # Wait a few seconds for analysis to complete
                await asyncio.sleep(5)
                async with session.get(analysis_url, headers=headers) as analysis_resp:
                    analysis_data = await analysis_resp.json()
                    stats = analysis_data.get("data", {}).get("attributes", {}).get("stats", {})

                    if stats:
                        embed = discord.Embed(
                            title=f"🛡️ VirusTotal Scan Result: {file.filename}",
                            color=discord.Color.blue()
                        )
                        embed.add_field(name="Malicious", value=stats.get("malicious", 0))
                        embed.add_field(name="Suspicious", value=stats.get("suspicious", 0))
                        embed.add_field(name="Undetected", value=stats.get("undetected", 0))
                        embed.add_field(name="Timeout", value=stats.get("timeout", 0))
                        await interaction.followup.send(embed=embed)
                    else:
                        await interaction.followup.send("⚠️ Analysis stats not available yet. Try again in a few seconds.")

            except Exception as e:
                await interaction.followup.send(f"❌ An error occurred: {e}")


async def setup(bot):
    await bot.add_cog(VirusCheck(bot))
