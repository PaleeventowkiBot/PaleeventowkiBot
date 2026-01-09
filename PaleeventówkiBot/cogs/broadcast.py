import discord
from discord.ext import commands

class Broadcast(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.has_permissions(administrator=True)
    async def broadcast(self, ctx, title, *, content):
        embed = discord.Embed(
            title=title,
            description=content,
            color=discord.Color.blue()
        )
        embed.set_footer(text=f"System • {discord.utils.utcnow().strftime('%d-%m-%Y %H:%M:%S')}")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Broadcast(bot))
