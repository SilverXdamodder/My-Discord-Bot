import discord
from discord.ext import commands, tasks

STICKY_CHANNEL_ID = 1170852733633441792  
MODS_ROLE_ID = 1  

STICKY_MESSAGE = (
    "<a:exclamation:1189043462817984652> DO NOT TALK HERE <a:exclamation:1189043462817984652>\n"
    "> Sending any messages without mods posted will result in a **timeout**.\n"
    "> Mods that include web requests will have a 🐀 reaction under them, so be careful when using them.\n"
    "> Remember, the official ii's Stupid Menu download will always be in <#1170117473912238150>."
)

class StickyNotes(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.last_sticky_id = None
        self.sticky_loop.start()

    def cog_unload(self):
        self.sticky_loop.cancel()

    async def send_sticky(self):
        channel = self.bot.get_channel(STICKY_CHANNEL_ID)
        if not channel:
            return

        
        if self.last_sticky_id:
            try:
                msg = await channel.fetch_message(self.last_sticky_id)
                await msg.delete()
            except discord.NotFound:
                pass
            except Exception as e:
                print(f"❌ Failed to delete previous sticky: {e}")

       
        msg = await channel.send(STICKY_MESSAGE)
        self.last_sticky_id = msg.id

    @tasks.loop(seconds=5)  
    async def sticky_loop(self):
        await self.bot.wait_until_ready()
        await self.send_sticky()

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if message.author.bot:
            return
        if message.channel.id != STICKY_CHANNEL_ID:
            return

        
        has_dll = any(att.filename.lower().endswith(".dll") for att in message.attachments)
        if not has_dll:
            
            try:
                await message.delete()
                await message.author.timeout(duration=24*60*60, reason="Message did not contain a .dll file")
                await message.channel.send(
                    f"{message.author.mention}, your message was deleted because it did not contain a file attachment "
                    "or the attached file did not end with '.dll'."
                )
            except Exception as e:
                print(f"❌ Failed to timeout or delete message: {e}")

        
        await self.send_sticky()


async def setup(bot: commands.Bot):
    await bot.add_cog(StickyNotes(bot))
