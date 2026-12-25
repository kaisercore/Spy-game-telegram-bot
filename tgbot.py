import asyncio
import config
import logging

from aiogram import Dispatcher, Bot

from app.handlers import router

bot = Bot(token=config.TOKEN)
dp = Dispatcher()

import app.func_spy as fc


async def reset_all_games_status():
  data = await fc.get_player_data()

  for user_id in data:
    data[user_id]["game_status"] = "off"
    
  await fc.dump_player_data(data)
  print("✅ У всех пользователей статус игры успешно изменен на 'off'.")


async def main():
    dp.include_router(router) 
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    #logging.basicConfig(level=logging.INFO)
    try:
        print("Бот запущен")
        asyncio.run(main())
    except KeyboardInterrupt:
        asyncio.run(reset_all_games_status())    
        print("Бот остановлен")