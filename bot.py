import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# ---- Загружаем токен ----
with open("token.txt", "r") as f:
    TOKEN = f.read().strip()

# ---- Загружаем слова из файла ----
def load_words():
    with open("words.txt", "r", encoding="utf-8") as f:
        return [line.strip().lower() for line in f if line.strip()]

words = load_words()

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ---- /start ----
@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Привет 👋 Отправь слово — я проверю его в файле ✅")

# ---- /reload — перечитать файл ----
@dp.message(Command("reload"))
async def reload_file(message: types.Message):
    global words
    words = load_words()
    await message.answer("📂 Файл обновлён ✅")

# ---- Проверка слов ----
@dp.message()
async def check_word(message: types.Message):
    text = message.text.lower().strip()

    found = [w for w in words if text in w]

    if found:
        await message.answer("✅ Найдено:\n" + "\n".join(found))
    else:
        await message.answer("❌ Не найдено в файле")

# ---- Запуск ----
if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))
