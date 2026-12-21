
import os
import logging

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MARKETS = [
    "EUR/USD OTC",
    "Smarty",
    "Google (Alphabet) OTC",
    "Camel Race Index",
    "AUD/CAD OTC",
    "EUR/AUD OTC",
    "AUD/NZD OTC",
    "GBP/CAD OTC"
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await markets(update, context)

async def markets(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = []

    for market in MARKETS:
        keyboard.append([
            InlineKeyboardButton(
                market,
                callback_data=market
            )
        ])

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.effective_message.reply_text(
        "📊 أهلاً بك في بوت تحليل الأسواق\n\n"
        "اختر السوق الذي تريد الاطلاع عليه:",
        reply_markup=reply_markup
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "الأوامر المتاحة:\n"
        "/start - تشغيل البوت\n"
        "/markets - عرض الأسواق\n"
        "/help - المساعدة"
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    market = query.data

    await query.message.reply_text(
        f"📊 السوق: {market}\n\n"
        "حالة التحليل: تجريبي\n"
        "اتجاه السوق: غير محدد\n\n"
        "لا تتوفر حالياً بيانات أسعار مباشرة لهذا السوق.\n"
        "لا يمكن إصدار توقع موثوق قبل ربط مصدر بيانات مناسب."
    )

def main():
    token = os.getenv("9060296550:AAFiUaKB36CiVXkJhQ6vNWm-HNdqBRmK1hg")

    if not token:
        raise RuntimeError("BOT_TOKEN غير موجود في إعدادات Railway")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("markets", markets))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(button))

    logger.info("Telegram bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
