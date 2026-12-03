import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello bhai! Main Addi Bot hu 🔥\n\n"
        "Bolo kya karna hai?\n"
        "/start - Bot chalu karne ke liye\n"
        "/help - Madad ke liye\n"
        "/about - Mere baare me"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Madad chahiye? Ye lo list:\n\n"
        "/start - Bot start karo\n"
        "/help - Ye list dekho\n"
        "/about - Addi Bot kaun hai?\n\n"
        "Aur kuch bhi likh do, main jawab dunga!"
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Main Addi Bot hu, Maharajganj se! 😎\n"
        "Mujhe mere malik ne banaya hai.\n"
        "Abhi main seekh raha hu, aage aur mast banunga."
    )

async def reply_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "hi" in text or "hello" in text or "hey" in text:
        await update.message.reply_text("Haan bhai bol! Kya haal hai? 😄")
    elif "kaise ho" in text:
        await update.message.reply_text("Ekdam mast hu bhai, tu bata! 🔥")
    elif "kya kar rahe" in text:
        await update.message.reply_text("Tera wait kar raha tha bhai 😎")
    else:
        await update.message.reply_text(f"Tune bola: {text}\n\nMain abhi yehi sab seekh raha hu!")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_all))
    print("Addi Bot Started...")
    app.run_polling()
