import asyncio
import discord
from discord.ext import commands
import config

COGS = ["cogs.tickets", "cogs.embeds", "cogs.config"]

async def main():
    intents = discord.Intents.default()
    intents.members = True
    intents.message_content = True

    bot = commands.Bot(intents=intents)

    @bot.event
    async def on_ready():
        print(f"Zalogowano jako {bot.user} (ID: {bot.user.id})")
        print(f"Serwery: {len(bot.guilds)}")
        print("─" * 30)

    for cog in COGS:
        bot.load_extension(cog)
        print(f"Załadowano: {cog}")

    await bot.start(config.TOKEN)

if __name__ == "__main__":
    asyncio.run(main())
