import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import pandas as pd
import numpy as np

# Bot Token (Render पर Environment Variable में डालना है)
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 Crypto IDX Signal Bot चालू है!")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Example dummy signal logic (तुम्हारे हिसाब से बदला जा सकता है)
    price = np.random.randint(100, 200)
    await update.message.reply_text(f"📊 Signal: BUY at {price}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signal", signal))

    print("✅ Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
