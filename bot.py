
import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.enums import ChatAction
from dotenv import load_dotenv

from gemini import ask_gemini, clear_history

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN .env faylida topilmadi!")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: Message):

    user_name = message.from_user.first_name

    text = (
        f"Assalomu alaykum, {user_name}! 👋\n\n"
        "Men IT LIVE o'quv markazining AI yordamchisiman. 🤖\n\n"
        "Sizga quyidagi mavzularda yordam bera olaman:\n\n"
        "💻 IT LIVE kurslari\n"
        "📚 Ta'lim yo'nalishlari\n"
        "💰 Kurs narxlari\n"
        "📍 O'quv markazi haqida\n"
        "📝 Ro'yxatdan o'tish\n\n"
        "Savolingizni yozing, men yordam beraman! 😊"
    )

    await message.answer(text)


@dp.message(Command("clear"))
async def clear_handler(message: Message):

    clear_history(message.from_user.id)

    await message.answer(
        "🧹 Suhbat tarixi tozalandi!\n\n"
        "Yangi savolingizni yuborishingiz mumkin."
    )


@dp.message(F.text)
async def chat_handler(message: Message):

    user_id = message.from_user.id
    user_text = message.text.strip()

    if not user_text:
        return

    if len(user_text) > 4000:
        await message.answer(
            "⚠️ Xabaringiz juda uzun. Iltimos, qisqaroq yozing."
        )
        return

    await bot.send_chat_action(
        chat_id=message.chat.id,
        action=ChatAction.TYPING
    )

    # Requests bloklovchi bo'lgani uchun alohida thread'da ishlaydi
    answer = await asyncio.to_thread(
        ask_gemini,
        user_id,
        user_text
    )

    # Telegram xabar uzunligi chegarasini hisobga olish
    for i in range(0, len(answer), 4000):
        await message.answer(answer[i:i + 4000])


@dp.message()
async def other_handler(message: Message):

    await message.answer(
        "ℹ️ Iltimos, savolingizni matn ko'rinishida yuboring."
    )


async def main():

    print("IT LIVE AI BOT ishga tushdi!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        pass
