import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

# 🔑 Bot token
TOKEN = "8285442976:AAFby44RFl_Sw0E_z7CzAelQMHGucbVyUnc"

# 📢 Kanallar ro‘yxati (ro‘yxat [list] ko‘rinishida bo‘lishi kerak!)
CHANNELS = ["@kompyuter_windowss"]

# 🎥 Kino fayllar (kod → file_id)
MOVIES = {
    "10": "BAACAgIAAxkBAAOtaQ7BKyvRf9_lpNogCkZ6OLxoL0oAAtGUAAIjCXBIIqDi5P5CXkg2BA",  
}

bot = Bot(token=TOKEN)
dp = Dispatcher()


# 🔹 Start komandasi
@dp.message(Command("start"))
async def start(message: types.Message):
    text = (
        "⚠️ *Botdan foydalanish uchun!*\n\n"
        "❗ Iltimos quyidagi kanallarga obuna bo‘ling ❗\n\n"
        "So‘ng '✅ Tekshirish' tugmasini bosing."
    )

    # Kanal tugmalari
    buttons = []
    for i, ch in enumerate(CHANNELS, start=1):
        buttons.append([InlineKeyboardButton(text=f"{i}- kanal", url=f"https://t.me/{ch.replace('@', '')}")])

    # Tekshirish tugmasi
    buttons.append([InlineKeyboardButton(text="✅ Tekshirish", callback_data="check_subs")])
    markup = InlineKeyboardMarkup(inline_keyboard=buttons)

    await message.answer(text, reply_markup=markup, parse_mode="Markdown")


# 🔎 Obuna holatini tekshirish
async def check_subscription(user_id: int) -> bool:
    for channel in CHANNELS:
        try:
            member = await bot.get_chat_member(channel, user_id)
            if member.status not in ["member", "administrator", "creator"]:
                return False
        except:
            return False
    return True


# 🔘 Tekshirish tugmasi bosilganda
@dp.callback_query(lambda c: c.data == "check_subs")
async def check_subs(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    if await check_subscription(user_id):
        await callback.message.edit_text("🔢 Kino kodini yuboring:")
    else:
        await callback.answer("🚫 Hali kanalga obuna bo‘lmadingiz!", show_alert=True)


# 🎬 Kino kodi yuborilganda
@dp.message()
async def send_movie(message: types.Message):
    user_id = message.from_user.id
    code = message.text.strip()

    if not await check_subscription(user_id):
        await message.answer("⚠️ Avval kanalga obuna bo‘ling!\n\n/start buyrug‘ini qayta yuboring.")
        return

    if code == "10":
        await message.answer("🎞 Kino yuklanmoqda...")
        await bot.send_video(chat_id=user_id, video=MOVIES[code], caption="🎬 Siz so‘ragan kino!\n\n🎬 ➺ Koloniya\n🌍 ➺ O'zbek Tilida [720p]\n⚔️ ➺ Janri: Jangari, Triller\n\n👉Kanalimiz https://t.me/kompyuter_windowss")
    else:
        await message.answer("❌ Bunday kodli kino topilmadi.")


# 🚀 Botni ishga tushirish
async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
