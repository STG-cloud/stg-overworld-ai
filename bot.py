import os
import discord
from discord.ext import commands
from google import genai

DISCORD_TOKEN = os.environ["DISCORD_TOKEN"]
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]

client_ai = genai.Client(api_key=GEMINI_API_KEY)

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"STG OVERWORLD AI online as {bot.user}")

@bot.event
async def on_member_join(member):
    channel = member.guild.system_channel

    if channel is None:
        return

    try:
        response = client_ai.models.generate_content(
            model="gemini-flash-latest",
            contents=(
                f"Write a unique, exciting, friendly welcome message "
                f"for {member.display_name}, who just joined the "
                f"gaming Minecraft community STG OVERWORLD. "
                f"Use professional gaming-community style, English, "
                f"and 2-3 sentences. Do not use markdown."
            )
        )

        message = response.text.strip()

    except Exception:
        message = (
            f"Welcome to STG OVERWORLD, {member.mention}! "
            "We're glad you're here. Get ready for adventure!"
        )

    await channel.send(f"{member.mention}\n{message}")

bot.run(DISCORD_TOKEN)
