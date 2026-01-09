import discord
from discord.ext import commands

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, *, reason=None):
        await member.ban(reason=reason)
        await ctx.send(f"{member} został zbanowany! Powód: {reason}")

    @commands.command()
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, *, reason=None):
        await member.kick(reason=reason)
        await ctx.send(f"{member} został wyrzucony! Powód: {reason}")

    @commands.command()
    @commands.has_permissions(moderate_members=True)
    async def timeout(self, ctx, member: discord.Member, duration: int, *, reason=None):
        await member.timeout(duration=discord.utils.utcnow() + discord.timedelta(seconds=duration), reason=reason)
        await ctx.send(f"{member} został ztimeoutowany na {duration} sekund! Powód: {reason}")

    @commands.command()
    @commands.has_permissions(kick_members=True)
    async def warn(self, ctx, member: discord.Member, *, reason=None):
        await ctx.send(f"{member} dostał ostrzeżenie! Powód: {reason}")

async def setup(bot):
    await bot.add_cog(Moderation(bot))
