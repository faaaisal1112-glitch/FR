
import os
import logging

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MARKETS = [
    "EUR/USD (OTC)",
    "Smarty",
    "Google (Alphabet) (OTC)",
    "Camel Race Index",
    "AUD/CAD (OTC)",
    "EUR/AUD (OTC)",
    "AUD/NZD (OTC)",
    "GBP/CAD (OTC)",
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = []

    for i, market in enumerate(MARKETS):
        keyboard.append([
            InlineKeyboardButton(
                market,
                callback_data=f"market_{i}"
            )
        ])

    await update.message.reply_text(
        "📊 مرحباً بك في بوت تحليل الأسواق\n\n"
        "اختر السوق الذي تريد تحليله:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data == "back":
        await start_from_query(query)
        return

    if data.startswith("market_"):
        index = int(data.split("_")[1])

        if index < 0 or index >= len(MARKETS):
            await query.edit_message_text("السوق غير موجود.")
            return

        market = MARKETS[index]

        keyboard = [
            [InlineKeyboardButton("🔄 تحديث التحليل",
                                  callback_data=f"market_{index}")],
            [InlineKeyboardButton("⬅️ رجوع للأسواق",
                                  callback_data="back")]
        ]

        await query.edit_message_text(
            f"📊 السوق: {market}\n\n"
            "حالة التحليل: بانتظار بيانات الأسعار.\n\n"
            "⚠️ لا يتوفر حالياً مصدر بيانات موثوق "
            "ومطابق لأسعار هذا السوق في EO Broker.\n\n"
            "لن أعرض اتجاه صعود أو هبوط دون بيانات فعلية.\n\n"
            "هذا البوت مخصص للتحليل التعليمي والمحاكاة.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


async def start_from_query(query):
    keyboard = []

    for i, market in enumerate(MARKETS):
        keyboard.append([
            InlineKeyboardButton(
                market,
                callback_data=f"market_{i}"
            )
        ])

    await query.edit_message_text(
        "📊 اختر السوق:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


def main():
    token = os.getenv("9060296550:AAFiUaKB36CiVXkJhQ6vNWm-HNdqBRmK1hg")

    if not token:
        raise ValueError("BOT_TOKEN is missing!")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    logger.info("Bot started successfully")
    app.run_polling()


if __name__ == "__main__":
    main()
