from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from gtts import gTTS
import os

TOKEN = "8240621123:AAG_BIbK_Ye2kr8WS7FMkwBqZiDf86RmR7E"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً!\n"
        "أرسل لي أي نص وسأحوّله إلى صوت 🎧"
    )

async def text_to_speech(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    # إنشاء ملف صوتي
    tts = gTTS(text=text, lang="ar")  # يمكنك تغيير اللغة
    file_name = "voice.mp3"
    tts.save(file_name)

    # إرسال الصوت
    await update.message.reply_audio(audio=open(file_name, "rb"))

    # حذف الملف بعد الإرسال
    os.remove(file_name)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_to_speech))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()