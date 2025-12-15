from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters,
)

# ========= عدّل فقط هنا =========
TOKEN = "8263586299:AAFHOKe9mIqN3tAwu1HTh_H9o4hnRNcKCmA"
ADMIN_ID = '6868257685'
# =================================

WELCOME_TEXT = "أصبر حبب راه جاي عبدو 🫦"


# /start من المستخدم
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME_TEXT)


# أي رسالة من المستخدم
async def user_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # رد تلقائي
    await update.message.reply_text(WELCOME_TEXT)

    # 🔥 Forward الرسالة للأدمن
    await context.bot.forward_message(
        chat_id=ADMIN_ID,
        from_chat_id=update.effective_chat.id,
        message_id=update.message.message_id
    )


# رد الأدمن (Reply على الرسالة المُعاد توجيهها)
async def admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id != ADMIN_ID:
        return

    # لازم Reply
    if not update.message.reply_to_message:
        await update.message.reply_text("❌ اعمل Reply على رسالة المستخدم")
        return

    forwarded = update.message.reply_to_message.forward_from

    if not forwarded:
        await update.message.reply_text("❌ هذه الرسالة ليست Forward من مستخدم")
        return

    user_id = forwarded.id

    # إرسال الرد للمستخدم
    await context.bot.send_message(
        chat_id=user_id,
        text=update.message.text
    )


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND & ~filters.User(ADMIN_ID),
            user_message
        )
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & filters.User(ADMIN_ID),
            admin_reply
        )
    )

    app.run_polling()


if __name__ == "__main__":
    main()
