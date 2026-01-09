import discord
from discord.ext import commands
from config import CHANNEL_WELCOME

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        channel = self.bot.get_channel(CHANNEL_WELCOME)
        if channel:
            embed = discord.Embed(
                title=f"Witaj na serwerze, {member.display_name}!",
                description=f"Cześć {member.mention}! Sprawdź #regulamin i #role-i-uprawnienia.",
                color=discord.Color.green()
            )
            embed.set_thumbnail(url=member.display_avatar.url)
            embed.set_footer(text=f"Dołączył: {member.joined_at.strftime('%d-%m-%Y %H:%M:%S')}")
            await channel.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Welcome(bot))
