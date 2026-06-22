import asyncio
import aiosqlite
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8327546831:AAErF5J9hd6XHp31CauFQZ02pLLefl1hDR4"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Создаём базу данных
async def init_db():
    async with aiosqlite.connect("users.db") as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()

# Команда /start
@dp.message(Command("start"))
async def start(message: types.Message):
    # Сохраняем пользователя
    async with aiosqlite.connect("users.db") as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (id, username, first_name) VALUES (?, ?, ?)",
            (message.from_user.id, message.from_user.username, message.from_user.first_name)
        )
        await db.commit()

    # Inline кнопка
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="ПОДКЛЮЧИТЬ ✅", url="https://t.me/твой_канал")]
    ])

    await message.answer("Добро пожаловать!", reply_markup=keyboard)

# Команда /stats — статистика
@dp.message(Command("stats"))
async def stats(message: types.Message):
    async with aiosqlite.connect("users.db") as db:
        async with db.execute("SELECT COUNT(*) FROM users") as cursor:
            count = await cursor.fetchone()
    await message.answer(f"👥 Всего пользователей: {count[0]}")

async def main():
    await init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())