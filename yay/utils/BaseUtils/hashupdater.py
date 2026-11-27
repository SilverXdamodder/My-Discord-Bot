import discord
from discord.ext import commands, tasks
import requests
import json
import os


ANNOUNCEMENT_CHANNEL = 123456789012345678 

HASH_FILE = "hash_data.json"

class HashUpdater(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.previous_hash = None
        self.load_previous_hash()
        self.check_updates.start()

    def cog_unload(self):
        self.check_updates.cancel()

    def load_previous_hash(self):
        """Load previous hash from file if it exists."""
        if os.path.exists(HASH_FILE):
            try:
                with open(HASH_FILE, "r") as f:
                    data = json.load(f)
                    self.previous_hash = data.get("previous_hash")
                    print(f"🔹 Loaded previous hash: {self.previous_hash}")
            except Exception as e:
                print(f"❌ Failed to load hash file: {e}")

    def save_previous_hash(self):
        """Save current hash to file."""
        try:
            with open(HASH_FILE, "w") as f:
                json.dump({"previous_hash": self.previous_hash}, f)
        except Exception as e:
            print(f"❌ Failed to save hash file: {e}")

    def fetch_latest_hash(self):
        """Fetch latest hash from Seralyth API."""
        try:
            response = requests.get(
                "https://api.seralyth.software/hash/Gorilla%20Tag_Data/Managed/Assembly-CSharp.dll",
                timeout=5
            )
            response.raise_for_status()
            data = response.json()
            return data.get("sha256")
        except Exception as e:
            print(f"❌ Could not get latest hash: {e}")
            return None

    @tasks.loop(minutes=10)
    async def check_updates(self):
        await self.bot.wait_until_ready()

        current_hash = self.fetch_latest_hash()
        if not current_hash:
            return

        
        if self.previous_hash is None:
            self.previous_hash = current_hash
            self.save_previous_hash()
            return

        
        if current_hash != self.previous_hash:
            channel = self.bot.get_channel(ANNOUNCEMENT_CHANNEL)
            if channel:
                embed = discord.Embed(
                    title="🦍 Gorilla Tag Update",
                    description=(
                        f"Gorilla Tag has updated on Steam!\n\n"
                        f"> **Previous Hash:** `{self.previous_hash}`\n"
                        f"> **Current Hash:** `{current_hash}`\n\n"
                        f"-# Powered by kingofnetflix"
                    ),
                    color=discord.Color.green()
                )
                await channel.send(embed=embed)

            self.previous_hash = current_hash
            self.save_previous_hash()

    @check_updates.before_loop
    async def before_check_updates(self):
        await self.bot.wait_until_ready()

async def setup(bot):
    await bot.add_cog(HashUpdater(bot))
