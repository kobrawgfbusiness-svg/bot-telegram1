import os
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

# Prende il token dalle variabili d'ambiente
TOKEN = os.getenv("TOKEN")
WEBHOOK_URL = os.getenv("WEBHOOK_URL") # es: https://nomeprogetto.up.railway.app

punteggi = {}


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    await update.message.reply_text("Analizzando i dati...")

    punteggi[user_id] = punteggi.get(user_id, 0) + 1

    await update.message.reply_text(
        f"Complimenti, hai risolto il caso! 🕵️\nCasi risolti: {punteggi[user_id]}"
    )


def main():
    if not TOKEN:
        raise RuntimeError("TOKEN non impostato nelle variabili d'ambiente")

    if not WEBHOOK_URL:
        raise RuntimeError("WEBHOOK_URL non impostato nelle variabili d'ambiente")

    application = Application.builder().token(TOKEN).build()

    # Gestore per le foto
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    port = int(os.getenv("PORT", 8080)) # Railway imposta PORT automaticamente

    # Avvia il bot in modalità webhook
    application.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=TOKEN, # il path sarà /<TOKEN>
        webhook_url=f"{WEBHOOK_URL}/{TOKEN}", # URL pubblico completo
    )


if __name__ == "__main__":
    main()

