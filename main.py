import discord
from discord.ext import commands

from parser import parse_input
from roller import rolar_dados
from utils import formatar_resultado_discord
from config import TOKEN
from mode import set_modo, get_modo

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')


@bot.command()
async def ping(ctx):
    await ctx.send("pong 🏓")


@bot.command()
async def hardcore(ctx, estado: str):
    if estado.lower() == "on":
        set_modo(ctx.guild.id, True)
        await ctx.send("⚔️ Modo hardcore ativado (karma desativado, RNG assist desativado.)")
    elif estado.lower() == "off":
        set_modo(ctx.guild.id, False)
        await ctx.send("🎲 Modo normal ativado (karma ativo.)")
    else:
        await ctx.send("Use: `!hardcore on` ou `!hardcore off`")


@bot.command()
async def roll(ctx, *, entrada: str):
    parsed = parse_input(entrada)

    if not parsed:
        await ctx.send("Use: `2d20+5`")
        return

    quantidade, lados, bonus = parsed

    hardcore = get_modo(ctx.guild.id)

    resultado = rolar_dados(
        quantidade,
        lados,
        bonus,
        ctx.author.id,
        hardcore
    )

    texto = formatar_resultado_discord(
        resultado,
        entrada,
        hardcore
    )

    await ctx.send(f"{ctx.author.mention} {texto}")


bot.run(TOKEN)
