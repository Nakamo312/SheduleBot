
import os
from aiogram import Bot, Router, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv

import asyncio

from handlers.user_private import user_private
from handlers.calbacks_handlle import buttons
load_dotenv()
API_TOKEN = os.environ.get("TELEGRAM_TOKEN")
bot = Bot(token=API_TOKEN, default=DefaultBotProperties(parse_mode= ParseMode.HTML))



dp = Dispatcher()

dp.include_router(user_private)
dp.include_router(buttons)

async def main():
    await dp.start_polling(bot)


asyncio.run(main())