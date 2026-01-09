import discord
from discord.ext import commands
from config import CHANNEL_VERIFICATION, ROLE_PLAYER

class Verification(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        channel = self.bot.get_channel(CHANNEL_VERIFICATION)
        if channel:
            msg = await channel.send(
                f"Cześć {member.mention}! Kliknij ✅, aby się zweryfikować."
            )
            await msg.add_reaction("✅")

    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload):
        if payload.channel_id != CHANNEL_VERIFICATION or str(payload.emoji) != "✅":
            return
        guild = self.bot.get_guild(payload.guild_id)
        member = guild.get_member(payload.user_id)
        role = discord.utils.get(guild.roles, name=ROLE_PLAYER)
        if role:
            await member.add_roles(role)
            print(f"{member} zweryfikowany i dostał rolę {ROLE_PLAYER}")

async def setup(bot):
    await bot.add_cog(Verification(bot))
