import os
import json
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# Load GitHub repos from repos.json
with open("repos.json", "r") as f:
    config = json.load(f)
    REPOS = config.get("repos", [])


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Logged in as {bot.user}")



async def load_extensions_from(folder: str):
    if not os.path.exists(folder):
        return
    for filename in os.listdir(folder):
        if filename.endswith(".py"):
            ext = f"{folder}.{filename[:-3]}"  
            try:
                await bot.load_extension(ext)
                print(f"🔹 Loaded {ext}")
            except Exception as e:
                print(f"❌ Failed to load {ext}: {e}")


async def load_all_extensions():
    await load_extensions_from("commands")
    await load_extensions_from("utils")


async def main():
    async with bot:
        await load_all_extensions()
        await bot.start(TOKEN)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
