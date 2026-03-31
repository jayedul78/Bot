import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TELEGRAM_BOT_TOKEN = "8362062134:AAHW6bUrv-SSdEN7eeG4S40iPB0hD9zdnbM"
HF_API_KEY = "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"

HF_MODEL = "google/flan-t5-large"
API_URL = f"https://router.huggingface.co/models/{HF_MODEL}"

headers = {
    "Authorization": f"Bearer {HF_API_KEY}"
}

def query_huggingface(prompt):
    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 100
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    print(response.status_code)
    print(response.text)

    if response.status_code != 200:
        return "⚠️ API Error! Check your key/model."

    result = response.json()

    if isinstance(result, dict) and "error" in result:
        return f"⚠️ {result['error']}"

    try:
        return result[0]["generated_text"]
    except:
        return str(result)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    reply = query_huggingface(user_message)
    await update.message.reply_text(reply)


if __name__ == "__main__":
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot is running...")
    app.run_polling()