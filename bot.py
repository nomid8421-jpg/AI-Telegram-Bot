from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8516971965:AAEVvlnrD5pheHBcvt1UVoeK-hrEXT3Ecpo"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام 🌹\n"
        "به ربات هوش مصنوعی خوش آمدید.\n"
        "سوالت را درباره تولید محتوا با AI بپرس."
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    await update.message.reply_text(
        f"شما گفتید:\n{text}"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

print("Bot is running...")

app.run_polling()