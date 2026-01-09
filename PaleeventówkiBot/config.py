import os

TOKEN = os.environ.get("DISCORD_TOKEN")
GUILD_ID = int(os.environ.get("GUILD_ID", 0))
CHANNEL_WELCOME = int(os.environ.get("CHANNEL_WELCOME", 0))
CHANNEL_VERIFICATION = int(os.environ.get("CHANNEL_VERIFICATION", 0))
CHANNEL_ANTICHEAT = int(os.environ.get("CHANNEL_ANTICHEAT", 0))
ROLE_PLAYER = os.environ.get("ROLE_PLAYER", "• Gracz •")
