import io
import aiohttp
import discord
from discord import app_commands
from discord.ext import commands
import json


with open("repos.json", "r") as f:
    config = json.load(f)
    REPOS = config.get("repos", [])


class ModSearch(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def search_repo(self, session, repo, mod_name):
        """Searches for a DLL file by name inside a GitHub repo root folder."""
        url = f"https://api.github.com/repos/{repo}/contents"
        async with session.get(url) as resp:
            if resp.status != 200:
                return None
            data = await resp.json()
            for file in data:
                if (
                    file["type"] == "file"
                    and file["name"].lower().endswith(".dll")
                    and mod_name.lower() in file["name"].lower()
                ):
                    return file
        return None

    @app_commands.command(
        name="mod-search",
        description="Search for a DLL mod by file name in GitHub repos"
    )
    async def mod_search(self, interaction: discord.Interaction, mod_name: str):
        await interaction.response.defer()

        async with aiohttp.ClientSession() as session:
            for repo in REPOS:
                file = await self.search_repo(session, repo, mod_name)
                if file:
                    async with session.get(file["download_url"]) as file_resp:
                        if file_resp.status == 200:
                            file_bytes = await file_resp.read()
                            discord_file = discord.File(
                                io.BytesIO(file_bytes),
                                filename=file["name"]
                            )
                            await interaction.followup.send(
                                content=f"✅ Found `{file['name']}` in **{repo}**",
                                file=discord_file
                            )
                            return

        await interaction.followup.send(f"❌ No DLL mod named `{mod_name}` found in the tracked repos.")


async def setup(bot):
    await bot.add_cog(ModSearch(bot))
