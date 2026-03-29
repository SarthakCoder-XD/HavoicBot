import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
load_dotenv()

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="h!",intents=intents)

TOKEN = os.getenv("TOKEN")

@bot.event
async def on_ready():
    print("Bot is online✅")
    await bot.tree.sync()


@bot.command()
async def ping(ctx):
    await ctx.send("pong")

@bot.tree.command()
async def hi(interaction: discord.Interaction):
    await interaction.response.send_message("Hi", ephemeral=True)

bot.run(TOKEN)

