import discord
from discord.ext import commands
from config import TOKEN

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="/", intents=intents)

# Ładowanie cogs
initial_extensions = [
    "cogs.moderation",
    "cogs.broadcast",
    "cogs.welcome",
    "cogs.verification",
    "cogs.tickets",
    "cogs.anticheat"
]

if __name__ == "__main__":
    for ext in initial_extensions:
        bot.load_extension(ext)

@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Activity(
        type=discord.ActivityType.playing,
        name="Bot wykonany przez xdominn7"
    ))
    print(f"{bot.user} jest online!")

bot.run(TOKEN)
