import asyncio
import os

from dotenv import load_dotenv

from myDiscordBot import MyDiscordBot
from utils import RED, RESET, getTime


async def main() -> None:
    # Wczytanie zmiennych środowiskowych z pliku .env
    load_dotenv()
    
    token      = os.getenv("BOT_TOKEN")
    channel_id = os.getenv("ID_CHANNEL")
    message_id = os.getenv("ID_STOP_MESSAGE")
    
    bot = MyDiscordBot(token, int(channel_id), int(message_id))

    try:
        await bot.start()
    except asyncio.CancelledError as error:
        print(f"{getTime()}{RED} Program został zatrzymany. {RESET}")
        print(error)
    finally:
        if not bot.is_closed():
            await bot.close()

if __name__ == "__main__":
    asyncio.run(main())
