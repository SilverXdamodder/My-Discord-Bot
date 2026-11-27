import discord
from discord.ext import commands, tasks
import aiohttp
import re

CHANNEL_ID = 1244077655452553246  # TSI channel

PRIMARY_API = "https://meme-api.com/gimme"
FALLBACK_API = "https://api.imgflip.com/get_memes"

class MemePoster(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.post_meme.start()

    def cog_unload(self):
        self.post_meme.cancel()

    async def fetch_meme(self, url):
        """Fetch a meme from a given API URL."""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=5) as resp:
                    if resp.status != 200:
                        return None
                    data = await resp.json()
                    if 'url' in data:
                        return data['url']
                    elif 'image' in data:
                        return data['image']
                    elif 'video' in data:
                        return data['video']
        except Exception as e:
            print(f"❌ Failed to fetch meme from {url}: {e}")
        return None

    async def get_next_meme_number(self, channel):
        """Look at the last bot message and extract the last meme number."""
        try:
            async for msg in channel.history(limit=50):  
                if msg.author == self.bot.user:
                    match = re.search(r"Meme #(\d+)", msg.content)
                    if match:
                        return int(match.group(1)) + 1
            return 1  
        except Exception as e:
            print(f"❌ Failed to get last meme number: {e}")
            return 1

    @tasks.loop(minutes=5)
    async def post_meme(self):
        await self.bot.wait_until_ready()
        channel = self.bot.get_channel(CHANNEL_ID)
        if not channel:
            return

        meme_url = await self.fetch_meme(PRIMARY_API)
        if not meme_url:
            meme_url = await self.fetch_meme(FALLBACK_API)
            if not meme_url:
                print("❌ Could not fetch a meme from either API.")
                return

        next_number = await self.get_next_meme_number(channel)
        try:
            await channel.send(f"Meme #{next_number}\n{meme_url}")
        except Exception as e:
            print(f"❌ Failed to send meme: {e}")

    @post_meme.before_loop
    async def before_post_meme(self):
        await self.bot.wait_until_ready()

async def setup(bot: commands.Bot):
    await bot.add_cog(MemePoster(bot))
