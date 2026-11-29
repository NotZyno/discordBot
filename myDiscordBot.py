import discord
from discord.ext import commands
import datetime as date
from cogs import CommandCog
from cogs import ListenerCog
from utils import getTime
from utils import RED, RESET, GRAY, GREEN


# Główna klasa bota
class MyDiscordBot(commands.Bot):
    def __init__(self, token, channel_id, message_id):
        self.TOKEN = token
        self.CHANNEL_ID = channel_id
        self.MESSAGE_ID = message_id

        # Uprawnienia bota
        intents = discord.Intents.default()
        intents.message_content = True
        intents.voice_states = True
        intents.messages = True

        # Inicjalizacja bota
        super().__init__(command_prefix='!', intents=discord.Intents.default())
        

        # Dodanie coga (Nw co to jest) potrzebne do komend
        async def hook():
            # Dodanie cogs ręcznie - deprecated, lepiej używać load_extension
            # await self.add_cog(CommandCog(self.bot))
            # await self.add_cog(ListenerCog(self.bot))

            # Ładowanie cogów poprzez rozszerzenia tzn cogi są ładowane przez funkcję setup w klasach modułu cogs
            await self.load_extension('cogs.commands')
            await self.load_extension('cogs.listeners')

            # Synchronizacja komend slash
            try:
                self.loop.create_task(self.sync_commands())
            except AttributeError as e:
                print(f"Error syncing commands: {e}")
        self.setup_hook = hook
            
        # Event na łączenie bota
        @self.event
        async def on_ready():
            print(f'[{self.getTime()}] LOGGED IN AS {GREEN}{self.user}{RESET}')
            try:
                # Wiadomość o włączeniu bota
                await self.wait_until_ready()
                channel = self.get_channel(1396137986193752134)  # Zamień na ID swojego kanału
                message_id = 1426708832469647390  # Zamień na ID swojej wiadomości
                msg = await channel.fetch_message(message_id)
                await msg.edit(embed=discord.Embed(title="Bot jest włączony", color=0x00ff00))
            except Exception as e:
                print(f"Error updating message: {e}")



        # Obsługa błędów komend
        @self.event
        async def on_command_error(ctx: commands.Context, error: commands.CommandError):
            print(f"Użytkownik {ctx.message.author} wywołał {ctx.command}: {error}")
            if ctx.message.content.startswith('!!'):
                return
            if isinstance(error, commands.CommandNotFound):
                if ctx.message.content.startswith('!'):
                    await ctx.send(f"Nie ma komendy {ctx.message.content}")
                return
    async def close(self):
        await super().close()

        msg = await self.get_channel(self.CHANNEL_ID).fetch_message(self.MESSAGE_ID) 
        await msg.edit(embed=discord.Embed(title="Bot został zatrzymany.", color=0xff0000))
        print(f"{getTime()}{RED} Bot został wyłączony. {RESET}")

    async def sync_commands(self):
        await self.wait_until_ready()
        try:
            await self.tree.sync() # Można ustawić na dany serwer (przyśpiesza to dodawanie komend slash)
        except Exception as e:
            print(f"Error syncing commands: {e}")

     # Getter Time
    def getTime(self):
        return date.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

