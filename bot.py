import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def bak(ctx):
    await ctx.send("Ne oldu.")

@bot.command()
async def kimsin(ctx):
    await ctx.send("ben chatbotum.")

@bot.command()
async def Gothamchess_hakkindaki_dusuncenne(ctx):
    await ctx.send("O potansiyel bir büyük usta.")

@bot.command()
async def can_you_win_against_sukuna(ctx):
    await ctx.send("Nah I'd win")

bot.run("GİZLİ TOKEN BURAYA")
