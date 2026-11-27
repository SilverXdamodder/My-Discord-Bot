import discord
from discord.ext import commands, tasks

CHANNEL_ID = 1183532196431134753

AD_MESSAGE = (
    "https://goldentrophy.software/\n"
    "**Goldentrophy Software** is a service.\n\n"
    "We offer services for **6 credits each.**\n"
    "✅ **Instant Response** via Discord\n"
    "✅ **Bulk Stock**\n"
    "✅ **Trusted by the Largest Communities**\n\n"
    "Interested? Join the Discord: https://discord.gg/r9tZmXyu3K"
)

class GoldenTrophyPoster(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.last_message_id = None
        self.refresh_ad.start()

    def cog_unload(self):
        self.refresh_ad.cancel()

    @tasks.loop(minutes=1)
    async def refresh_ad(self):
        await self.bot.wait_until_ready()
        channel = self.bot.get_channel(CHANNEL_ID)
        if not channel:
            return

        
        if self.last_message_id:
            try:
                msg = await channel.fetch_message(self.last_message_id)
                await msg.delete()
            except discord.NotFound:
                pass  
            except Exception as e:
                print(f"❌ Failed to delete previous ad: {e}")

        
        try:
            msg = await channel.send(AD_MESSAGE)
            self.last_message_id = msg.id
        except Exception as e:
            print(f"❌ Failed to send ad message: {e}")

    @refresh_ad.before_loop
    async def before_refresh_ad(self):
        await self.bot.wait_until_ready()

async def setup(bot: commands.Bot):
    await bot.add_cog(GoldenTrophyPoster(bot))
