from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = "{TOKEN}"



# ───────── START ─────────
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton("📲 WhatsApp", url="https://play.google.com/store/apps/details?id=com.whatsapp"),
            InlineKeyboardButton("📲 Instagram", url="https://play.google.com/store/apps/details?id=com.instagram.android")
        ],
        [
            InlineKeyboardButton("📲 Telegram", url="https://play.google.com/store/apps/details?id=org.telegram.messenger"),
            InlineKeyboardButton("📲 Facebook", url="https://play.google.com/store/apps/details?id=com.facebook.katana")
        ],
        [
            InlineKeyboardButton("📲 Messenger", url="https://play.google.com/store/apps/details?id=com.facebook.orca"),
            InlineKeyboardButton("📲 Snapchat", url="https://play.google.com/store/apps/details?id=com.snapchat.android")
        ],
        [
            InlineKeyboardButton("📲 TikTok", url="https://play.google.com/store/apps/details?id=com.zhiliaoapp.musically"),
            InlineKeyboardButton("📲 YouTube", url="https://play.google.com/store/apps/details?id=com.google.android.youtube")
        ],
        [
            InlineKeyboardButton("📲 Spotify", url="https://play.google.com/store/apps/details?id=com.spotify.music"),
            InlineKeyboardButton("📲 Netflix", url="https://play.google.com/store/apps/details?id=com.netflix.mediaclient")
        ],
        [
            InlineKeyboardButton("📲 Zoom", url="https://play.google.com/store/apps/details?id=us.zoom.videomeetings"),
            InlineKeyboardButton("📲 Google Maps", url="https://play.google.com/store/apps/details?id=com.google.android.apps.maps")
        ],
        [
            InlineKeyboardButton("📲 Gmail", url="https://play.google.com/store/apps/details?id=com.google.android.gm"),
            InlineKeyboardButton("📲 Google Drive", url="https://play.google.com/store/apps/details?id=com.google.android.apps.docs")
        ],
        [
            InlineKeyboardButton("📲 CapCut", url="https://play.google.com/store/apps/details?id=com.lemon.lvoverseas"),
            InlineKeyboardButton("📲 Canva", url="https://play.google.com/store/apps/details?id=com.canva.editor")
        ],
        [
            InlineKeyboardButton("📲 PicsArt", url="https://play.google.com/store/apps/details?id=com.picsart.studio"),
            InlineKeyboardButton("📲 UC Browser", url="https://play.google.com/store/apps/details?id=com.UCMobile.intl")
        ],
        [
            InlineKeyboardButton("📲 ShareIt", url="https://play.google.com/store/apps/details?id=com.lenovo.anyshare.gps"),
            InlineKeyboardButton("📲 MX Player", url="https://play.google.com/store/apps/details?id=com.mxtech.videoplayer.ad")
        ],
        [
            InlineKeyboardButton("📲 Truecaller", url="https://play.google.com/store/apps/details?id=com.truecaller"),
            InlineKeyboardButton("📲 Messenger Lite", url="https://play.google.com/store/apps/details?id=com.facebook.mlite")
        ],
    ]

    await update.message.reply_text(
        "📥 APK Download Bot\n\n👇 Choose any app to download:\n\n⚡ Powered by @BOTFACTRYROBOT",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ───────── RUN BOT ─────────
def run_bot():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("🤖 APK Bot Running...")
    app.run_polling()


if __name__ == "__main__":
    run_bot()