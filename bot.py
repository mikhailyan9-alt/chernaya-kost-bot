
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

API_TOKEN = '7763675820:AAG0MCmRqWV1aJW3k83ydG4HqUXFzzTFnJY'
CHANNEL_ID = '@chernayakost_test'  # ЗАМЕНИ на точное имя канала

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['post'])
async def send_post(message: types.Message):
    await bot.send_message(chat_id=CHANNEL_ID, text='🧔 Пост залетел в ленту. Проверка связи.')

if __name__ == '__main__':
    executor.start_polling(dp)
