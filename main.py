
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

# NEX NEWS settings
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_USERNAME = "@NexNewsET"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "ሰላም! 👋\n\n"
        "እንኳን ወደ NEX NEWS Assistant በደህና መጡ።\n"
        "BEYOND THE HEADLINES\n\n"
        "የዜና ማጠቃለያና የመረጃ አገልግሎት በቅርቡ ይጀምራል።"
    )
    await update.message.reply_text(message)

async def test(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "የሙከራ መልዕክት ለመላክ፦ /test ዜናውን እዚህ ጻፍ"
        )
        return

    news = " ".join(context.args)
    try:
        await context.bot.send_message(
            chat_id=CHANNEL_USERNAME,
            text=f"📰 NEX NEWS — የሙከራ ዜና\n\n{news}\n\nSource: Test"
        )
        await update.message.reply_text("የሙከራ መልዕክቱ ወደ Channel ተልኳል።")
    except Exception as error:
        logging.exception("Could not publish test message")
        await update.message.reply_text(
            "መልዕክቱን መላክ አልተሳካም። የChannel ፈቃድና የBot አስተዳዳሪነት እንፈትሻለን።"
        )

def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing from environment variables")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("test", test))

    print("NEX NEWS Assistant is ready.")
    app.run_polling()

if __name__ == "__main__":
    main()
