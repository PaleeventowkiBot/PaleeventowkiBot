import discord
from discord.ext import commands
from config import CHANNEL_ANTICHEAT
from PIL import Image, ImageDraw, ImageFont

class Anticheat(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.counter = 0

    @commands.command()
    async def ban_alert(self, ctx, member_name, *, reason):
        self.counter += 1
        image = Image.open("assets/ban_template.png")
        draw = ImageDraw.Draw(image)
        font = ImageFont.load_default()
        draw.text((10, 10), f"{member_name}", fill="white", font=font)
        draw.text((10, 30), f"Powód: {reason}", fill="white", font=font)
        draw.text((10, 50), f"Licznik zbanowanych: {self.counter}", fill="white", font=font)
        image.save("assets/temp.png")

        channel = self.bot.get_channel(CHANNEL_ANTICHEAT)
        await channel.send(file=discord.File("assets/temp.png"))

async def setup(bot):
    await bot.add_cog(Anticheat(bot))
