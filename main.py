import asyncio
from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import CommandStart

# 🔒 BOT TOKENGIZNI SHU YERGA JOYLANG (BotFather'dan olingan)
BOT_TOKEN = "8441927627:AAGpO2nWNLPQk0k66CTTvM1S2zdJxwjcRno"

router = Router()


@router.message(CommandStart())
async def start_cmd(message: types.Message):
    # Foydalanuvchining shaxsiy ID raqami va ismini olish
    user_id = message.from_user.id
    first_name = message.from_user.first_name

    text = (
        f"👋 Salom, {first_name}!\n\n"
        f"Sizning shaxsiy Telegram ID raqamingiz:\n"
        f"🆔 `{user_id}`\n\n"
        f"📌 *ID raqam ustiga bir marta bossangiz, avtomatik nusxalanadi (copy bo'ladi).* "
        f"Uni boshqa botlarga adminlikka qo'shishda yoki dasturlashda ishlata olasiz."
    )
    await message.answer(text, parse_mode="Markdown")


# Agar start bosmasdan shunchaki harf yoki xabar yuborsa ham ID sini qaytaradi
@router.message()
async def send_id_on_message(message: types.Message):
    user_id = message.from_user.id
    await message.answer(
        f"👤 Sizning shaxsiy ID raqamingiz:\n"
        f"🆔 `{user_id}`",
        parse_mode="Markdown"
    )


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
