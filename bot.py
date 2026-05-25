
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from google import genai
import os

# Gemini API
client = genai.Client(api_key=os.getenv("AIzaSyCos_5tsvJ7AHuzeSbKm-N4Iv8ODe0CjAs"))

BOT_TOKEN = os.getenv("8921054348:AAH87lwokUtqUt4jQwnxCbPT5S4bhylkj8Q
")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message
    )

    await update.message.reply_text(response.text)

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

print("Bot Running...")

app.run_polling()
