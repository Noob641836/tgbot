import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TG_BOT_TOKEN = '8315721130:AAE8cSVGCaxr4JJkO85xdneKX6AOPjZ80h4'
BASE_LINK_PREFIX = ''  # будем получать от пользователя
user_data_store = {}   # временное хранилище для каждого пользователя

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_data_store[user_id] = {}
    await update.message.reply_text('Ебать, ты ленивый, ну кидай ссылку, я помогу \nссылку кидай без цифр, но "-" не убирать\nпримерhttps://t.me/nft/SnoopDogg-')

# Получение ссылки
async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id in user_data_store and "link" not in user_data_store[user_id]:
        user_data_store[user_id]["link"] = update.message.text.strip()
        await update.message.reply_text("Только смотри,бля, внимательно!введи диапазон чисел в формате:\n75000 75150")
    elif user_id in user_data_store and "link" in user_data_store[user_id] and "range" not in user_data_store[user_id]:
        try:
            start_id, end_id = map(int, update.message.text.strip().split())
            user_data_store[user_id]["range"] = (start_id, end_id)

            link_prefix = user_data_store[user_id]["link"]
            await update.message.reply_text(f"На с {start_id} по {end_id}...")

            for i in range(start_id, end_id + 1):
                link = f"{link_prefix}{i}"
                await update.message.reply_text(link)
                await asyncio.sleep(0.5)

            del user_data_store[user_id]  # очищаем данные
        except:
            await update.message.reply_text("Ты что, тупой? Я же сказал, смотри внимательно!!!")

def main():
    app = ApplicationBuilder().token(TG_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_link))

    print("Бот запущен.")
    app.run_polling()

if __name__ == "__main__":
    main()

