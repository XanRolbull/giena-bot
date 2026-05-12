# bot.py
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import MenuButtonWebApp, WebAppInfo

# Вставь свой токен сюда
BOT_TOKEN = "8671600602:AAHzxBVeN8HMo6L7e-MTHAUE9gzLwizibP8"
# URL, по которому будет доступен наш сервер (обсудим ниже)
WEBAPP_URL = "https://ethanol-statute-register.ngrok-free.dev"  # или ngrok адрес

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

async def on_startup():
    # Устанавливаем кнопку меню у бота
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(
            text="Замутить квест",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    )
    print("Бот запущен, кнопка меню установлена")

async def main():
    await on_startup()
    # Запускаем поллинг (ждём сообщений)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())