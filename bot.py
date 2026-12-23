
import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot connecté : {bot.user}")
    print("Le bot est prêt à discuter en français !")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if bot.user in message.mentions:
        question = message.content.replace(
            f"<@{bot.user.id}>", ""
        ).replace(f"<@!{bot.user.id}>", "").strip()

        await message.channel.send(
            "Salut ! 🇫🇷 Je suis ton assistant OSINT. "
            "Pour le moment, je peux t'aider avec des notions "
            "OSINT, la vérification de sources publiques et "
            "la détection de faux comptes. "
            "Pose-moi ta question !"
        )

    await bot.process_commands(message)

@bot.command()
async def ping(ctx):
    await ctx.send("Pong ! 🏓")

token = os.getenv("DISCORD_TOKEN")
if token:
    bot.run(token)
else:
    print("Erreur : le token DISCORD_TOKEN est manquant.")
