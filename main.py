import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"VIBES شغال - {bot.user}")
    await bot.change_presence(activity=discord.Game(name="!help | VIBES"))

@bot.command()
async def ping(ctx):
    await ctx.send("بونج! VIBES شغال 🔥")

@bot.command()
async def hello(ctx):
    await ctx.send(f"اهلا يا {ctx.author.mention} ❤️")

bot.run(os.getenv("TOKEN")) 
