import discord
from discord import app_commands
from discord.ext import commands

class FalsePositive(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(
        name="falsepositive",
        description="Explains false positive malware detections."
    )
    async def falsepositive(self, interaction: discord.Interaction):
        message = (
            "[HackTool](<https://www.malwarebytes.com/blog/detections/riskware-hacktool>) and "
            "[RiskTool](<https://friendlycaptcha.com/wiki/what-is-risktool/>) detections **do not** mean the file is always bad... "
            "in some cases these detections are related to legitimate programs which can be misused by others for nefarious purposes.\n\n"
            "The **consensus among most experts** is that if **90%+** of the results of an online file analysis "
            "(VirusTotal, Jotti's virusscan, MetaDefender, Hybrid-Analysis, etc) indicate a file submission is clean, "
            "then you can disregard the other detection(s) as a [false positive.](<https://www.tomsguide.com/news/what-are-false-positives-and-how-to-avoid-them>) "
            "..especially if the detection is more generic, suspicious, [potentially unwanted (PUPs)](<https://blog.malwarebytes.org/threat-analysis/2014/10/encountering-the-wild-pup-2/>) "
            "and/or was made by any of the lesser known security vendors. "
            "This is typically due to the security program's [heuristic analysis](<https://en.wikipedia.org/wiki/Heuristic_analysis>) "
            "engine which provides the ability to detect possible new variants of malware.\n\n"
            "- [quietman7 MVP Alumni, Microsoft Answers Volunteer Moderator](<https://answers.microsoft.com/en-us/windows/forum/all/trojanwin32kepavllrfn-virus-or-windows-defender/c86417af-6445-4f18-bce1-e4e541346f29>)"
        )
        await interaction.response.send_message(message, ephemeral=False)

async def setup(bot: commands.Bot):
    await bot.add_cog(FalsePositive(bot))
