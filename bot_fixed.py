
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8925403758:AAFcvZNzVMVg_tb8Qq0sGdX8DCi5zEB59Hg"

COUNTRIES = [
    ("🇧🇷","BRAZIL"),("🇦🇷","ARGENTINA"),("🇫🇷","FRANCE"),("🇪🇸","SPAIN"),
    ("🇩🇪","GERMANY"),("🇵🇹","PORTUGAL"),("🇯🇵","JAPAN"),("🇲🇦","MOROCCO"),
    ("🇺🇸","USA"),("🇨🇦","CANADA"),("🇲🇽","MEXICO"),("🇸🇦","KSA"),
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[InlineKeyboardButton("🌍 Countries", callback_data="countries")],
          [InlineKeyboardButton("🏆 Leaderboard", callback_data="leaderboard")]]
    await update.message.reply_text(
        "🏆 Welcome to the World Cup Meme League\n\n24 Nations. 24 Meme Coins. 1 Trophy.",
        reply_markup=InlineKeyboardMarkup(kb)
    )

async def click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if q.data == "countries":
        buttons = [[InlineKeyboardButton(f"{f} {n}", callback_data=n)] for f,n in COUNTRIES]
        await q.edit_message_text("Choose a country:", reply_markup=InlineKeyboardMarkup(buttons))
    elif q.data == "leaderboard":
        await q.edit_message_text("🏆 Leaderboard\n1. 🇧🇷 BRAZIL\n2. 🇫🇷 FRANCE\n3. 🇯🇵 JAPAN")
    else:
        await q.edit_message_text(f"{q.data}\n\nOne dream: the first.\nSupport your nation!")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(click))

if __name__ == "__main__":
    app.run_polling()
