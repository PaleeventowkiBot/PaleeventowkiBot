import discord
from discord.ext import commands
from config import GUILD_ID, ROLE_PLAYER

class Tickets(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ticket(self, ctx, *, topic):
        guild = self.bot.get_guild(GUILD_ID)
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            discord.utils.get(guild.roles, name=ROLE_PLAYER): discord.PermissionOverwrite(read_messages=True)
        }
        channel = await guild.create_text_channel(f"ticket-{ctx.author.name}", overwrites=overwrites)
        await channel.send(f"{ctx.author.mention} utworzył ticket: {topic}")

    @commands.command()
    async def close_ticket(self, ctx):
        await ctx.channel.delete()

async def setup(bot):
    await bot.add_cog(Tickets(bot))
