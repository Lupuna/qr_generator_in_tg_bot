import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from handlers import router

dp = Dispatcher()


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
