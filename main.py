import asyncio
import logging
import os
import requests
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from dotenv import load_dotenv

# 1. Загружаем переменные из скрытого файла .env
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# 2. Включаем логирование, чтобы видеть ошибки в консоли
logging.basicConfig(level=logging.INFO)

# 3. Создаем объекты бота и диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- ЛОГИКА БОТА ---

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Я покажу, где сейчас летит МКС.\n"
        "Напиши или нажми команду: /iss"
    )

# Обработчик команды /iss
@dp.message(Command("iss"))
async def cmd_iss(message: types.Message):
    # API, которое отдает координаты (бесплатное)
    url = "http://api.open-notify.org/iss-now.json"
    
    try:
        # Делаем запрос к сайту NASA/OpenNotify
        response = requests.get(url)
        data = response.json() # Превращаем ответ в словарь Python
        
        # Достаем широту и долготу
        latitude = float(data['iss_position']['latitude'])
        longitude = float(data['iss_position']['longitude'])
        
        # Самое крутое: отправляем не текст, а точку на карте!
        await message.answer_location(latitude=latitude, longitude=longitude)
        await message.answer(f"Координаты: {latitude}, {longitude}")
        
    except Exception as e:
        await message.answer("Упс, не удалось связаться с МКС. Попробуй позже.")
        print(f"Ошибка: {e}")

# --- ЗАПУСК ---
async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
