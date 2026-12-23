import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.filters import CommandStart
from aiogram.types import Message
from config import TOKEN, PROXY 

logging.basicConfig(level=logging.INFO,stream=sys.stdout)
session = AiohttpSession(proxy=PROXY) if PROXY else None
bot = Bot(token=TOKEN, session=session)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привет! Работает.")


@dp.message()
async def echo(message: Message):
    await message.answer(message.text)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())