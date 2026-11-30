import discord
from discord.ext import commands
from discord import app_commands
import datetime as date
from discordBot.myDiscordBot import MyDiscordBot
from utils import fetchAPI, fetchToken
import requests
import os
from utils import getTime
from utils.colors import *

# Co to jest?
class ListenerCog(commands.Cog):
    def __init__(self, bot: "MyDiscordBot"):
        self.bot = bot

    # Reakcja na wiadomość
    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        print(f"{getTime()}{RESET} Użytkownik: {message.author} wysłał wiadomość: " f"{message.content.replace(f'<@{message.mentions[0].id}>', '@'+message.mentions[0].name) if message.mentions else {getTime()} + message.content}") # Pierdzielenie
        if message.author == self.bot.user:
            return
        # if message.author.id == 529349846218309652:
        #     await message.channel.send("Potrzebujesz antyperspirantu!")
        #     return
        if message.channel.name != "bot-ai":
            await message.channel.send("Wiadomości mogą być wysyłane tylko w kanale #bot-ai")
            return
        # if not message.content.startswith('!!'):
        #     return


    # Event na zmianę stanu głosowego tzn. dołączenie/opuszczenie kanału
    @commands.Cog.listener()
    async def on_voice_state_update(self, member: discord.Member, before: discord.VoiceState, after: discord.VoiceState):
        if before.channel == after.channel:
            print(f"{getTime()} Użytkownik {member} wyciszył się" if member.voice.self_mute else f"{getTime()} Użytkownik {member} odciszył się")
        elif before.channel is not None and before.channel != after.channel:
            print(f"{getTime()} Użytkownik: {member} zmienił stan głosowy z {before.channel} na {after.channel}")
        elif before.channel is None and after.channel is not None:
            print(f"{getTime()} Użytkownik: {member} dołączył do kanału {after.channel}")
        elif before.channel is not None and after.channel is None:
            print(f"{getTime()} Użytkownik: {member} opuścił kanał {before.channel}")
        return
    
# Potrzebne do reloadowania coga, ładowanie coga
async def setup(bot: commands.Bot):
    await bot.add_cog(ListenerCog(bot))
