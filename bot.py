from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    CallbackQueryHandler,
)
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TOKEN = "7755204041:AAE4TL40j1FScU0vUlixVJBXNfcSpi5B2HE"

REGISTER_URL = "https://www.bk8wallet.com/km-kh/register?affid=47840"
CHANNEL_URL = "https://t.me/BK8lucky_winner"
CS_URL = "https://t.me/bk8sports7777"

WELCOME_CAPTION = """
<b>BK8 Cambodia - កាស៊ីណូអនឡាញល្អបំផុត 🇰🇭</b>

សូមស្វាគមន៍មកកាន់ 🅱️k8️⃣❤️អនឡាញកាស៊ីណូ
ធំបំផុត និងគួរឱ្យទុកចិត្តបំផុត!
ធ្វើការដាក់ទឹកប្រាក់ឥឡូវនេះ 
និងទទួលបានរហូតដល់ 
100% - 288% ឬ USD 100💸 - USD 288💸 
ប្រាក់រង្វាន់ស្វាគមន៍ភ្លាមៗនៅក្នុងកាស៊ីណូ កីឡា ហ្គេមស្លុត បាញ់ត្រី។ល។ 

សូមចុចតំណភ្ជាប់ខាងក្រោមដើម្បីចុះឈ្មោះ
"""

PROMO_CAPTION = """🎁 <b>ប្រូម៉ូសិនពិសេស BK8 Cambodia!</b>

ទទួលបានប្រាក់រង្វាន់ស្វាគមន៍រហូតដល់ <b>100% - 288%</b> ឬ <b>USD 100 - USD 288</b>!
ចុចចុះឈ្មោះឥឡូវនេះដើម្បីទទួលសិទ្ធិភ្លាមៗ។"""

REGISTER_GUIDE_TEXT = """📝 <b>របៀបចុះឈ្មោះ BK8:</b>

1. ចុចលើប៊ូតុង "ចុះឈ្មោះ Register"
2. បំពេញព័ត៌មានផ្ទាល់ខ្លួនរបស់អ្នក
3. បញ្ជាក់លេខទូរស័ព្ទរបស់អ្នក
4. បង្កើតឈ្មោះអ្នកប្រើ និងពាក្យសម្ងាត់
5. ចុះឈ្មោះជាបញ្ចប់

បន្ទាប់ពីចុះឈ្មោះជាបញ្ចប់ អ្នកអាចដាក់ប្រាក់ភ្លាមៗ!"""

DEPOSIT_GUIDE_TEXT = """💰 <b>របៀបដាក់ប្រាក់:</b>

1. ចូលកាន់គណនីរបស់អ្នក
2. ចុចលើផ្ទាំង "ដាក់ប្រាក់"
3. ជ្រើសរើសវិធីសាស្ត្រដាក់ប្រាក់
4. បញ្ចូលចំនួនទឹកប្រាក់ដែលអ្នកចង់ដាក់
5. ធ្វើតាមជំហានបន្តបន្ទាប់ដើម្បីបញ្ចប់ការដាក់ប្រាក់

ប្រាក់នឹងត្រូវបញ្ចូលទៅក្នុងគណនីអ្នកភ្លាមៗ!"""

REGISTER_VIDEO_CAPTION = """🎥 <b>វីដេអូណែនាំពីរបៀបចុះឈ្មោះ BK8</b>

សូមមើលវីដេអូនេះដើម្បីយល់ពីដំណើរការចុះឈ្មោះរបស់អ្នកឱ្យកាន់តែងាយស្រួល។
បន្ទាប់ពីមើលវីដេអូ អ្នកអាចចុចពាក្យ "ចុះឈ្មោះ Register" ដើម្បីចាប់ផ្តើម។"""

DEPOSIT_VIDEO_CAPTION = """🎥 <b>វីដេអូណែនាំពីរបៀបដាក់ប្រាក់ BK8</b>

សូមមើលវីដេអូនេះដើម្បីធ្វើការដាក់ប្រាក់បានត្រឹមត្រូវ និងរហ័ស។"""


def find_media_by_stem(stem_name: str, media_type: str = "any") -> str | None:
    photo_exts = {".jpg", ".jpeg", ".png", ".webp"}
    video_exts = {".mp4", ".mov", ".avi", ".mkv", ".webm"}

    if media_type == "photo":
        allowed_exts = photo_exts
    elif media_type == "video":
        allowed_exts = video_exts
    else:
        allowed_exts = photo_exts | video_exts

    try:
        for fname in os.listdir(BASE_DIR):
            full_path = os.path.join(BASE_DIR, fname)
            if not os.path.isfile(full_path):
                continue
            name_part, ext_part = os.path.splitext(fname)
            if name_part.lower() == stem_name.lower() and ext_part.lower() in allowed_exts:
                return full_path
    except Exception as e:
        print(f"កំហុសស្វែងរក file {stem_name}: {e}")
    return None


async def send_media_smart(
    context: ContextTypes.DEFAULT_TYPE,
    chat_id: int,
    stem_name: str,
    caption: str,
    reply_markup=None,
    fallback_text: str | None = None,
):
    video_path = find_media_by_stem(stem_name, "video")
    if video_path:
        with open(video_path, "rb") as f:
            await context.bot.send_video(
                chat_id=chat_id,
                video=f,
                caption=caption,
                parse_mode="HTML",
                supports_streaming=True,
                reply_markup=reply_markup,
            )
        return

    photo_path = find_media_by_stem(stem_name, "photo")
    if photo_path:
        with open(photo_path, "rb") as f:
            await context.bot.send_photo(
                chat_id=chat_id,
                photo=f,
                caption=caption,
                parse_mode="HTML",
                reply_markup=reply_markup,
            )
        return

    await context.bot.send_message(
        chat_id=chat_id,
        text=fallback_text or caption,
        parse_mode="HTML",
        reply_markup=reply_markup,
    )


def get_main_menu_markup() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("ចុះឈ្មោះ Register ✍🏼", url=REGISTER_URL)],
        [InlineKeyboardButton("របៀបចុះឈ្មោះ💻", callback_data="register_guide")],
        [InlineKeyboardButton("របៀបដាក់ប្រាក់ 💰", callback_data="deposit_guide")],
        [InlineKeyboardButton("ប្រូម៉ូសិនពិសេស 🎁", callback_data="promo_info")],
        [InlineKeyboardButton("ឆានែលអ្នកឈ្នះរង្វាន់ 🏆", url=CHANNEL_URL)],
        [InlineKeyboardButton("ផ្នែកសេវាអតិថិជន CS🧑🏼‍💻", url=CS_URL)],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_guide_action_markup() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("ចុះឈ្មោះ Register ✍🏼", url=REGISTER_URL)],
        [InlineKeyboardButton("ឆានែលអ្នកឈ្នះរង្វាន់ 🏆", url=CHANNEL_URL)],
        [InlineKeyboardButton("ផ្នែកសេវាអតិថិជន CS🧑🏼‍💻", url=CS_URL)],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.effective_chat or not update.message:
        return

    chat_id = update.effective_chat.id

    game_button = KeyboardButton(
        text="🎰 ចុចលេង 🎮",
        web_app=WebAppInfo(url=REGISTER_URL),
    )
    reply_markup = ReplyKeyboardMarkup([[game_button]], resize_keyboard=True)

    try:
        # 1. សារស្វាគមន៍ + ប៊ូតុងចុចលេង
        await context.bot.send_message(
            chat_id=chat_id,
            text="សូមស្វាគមន៍! ចុចប៊ូតុងខាងក្រោមដើម្បីចាប់ផ្តើម៖",
            reply_markup=reply_markup,
        )

        # 2. រូបភាព welcome + Inline Buttons ម៉ឺនុយ
        await send_media_smart(
            context=context,
            chat_id=chat_id,
            stem_name="welcome",
            caption=WELCOME_CAPTION,
            reply_markup=get_main_menu_markup(),
        )

    except Exception as e:
        print(f"កំហុសក្នុងការផ្ញើសារ៖ {e}")
        await update.message.reply_text("⚠️ មានបញ្ហាក្នុងការផ្ញើសារ ឬឯកសារ។")


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if not query or not query.message:
        return

    chat_id = query.message.chat_id
    await query.answer()

    try:
        if query.data == "register_guide":
            await send_media_smart(
                context=context,
                chat_id=chat_id,
                stem_name="register_guide",
                caption=REGISTER_GUIDE_TEXT,
                reply_markup=get_guide_action_markup(),
            )
            if find_media_by_stem("register_video", "video"):
                await send_media_smart(
                    context=context,
                    chat_id=chat_id,
                    stem_name="register_video",
                    caption=REGISTER_VIDEO_CAPTION,
                )

        elif query.data == "deposit_guide":
            await send_media_smart(
                context=context,
                chat_id=chat_id,
                stem_name="deposit_guide",
                caption=DEPOSIT_GUIDE_TEXT,
                reply_markup=get_guide_action_markup(),
            )
            if find_media_by_stem("deposit_video", "video"):
                await send_media_smart(
                    context=context,
                    chat_id=chat_id,
                    stem_name="deposit_video",
                    caption=DEPOSIT_VIDEO_CAPTION,
                    reply_markup=get_guide_action_markup(),
                )

        elif query.data == "promo_info":
            await send_media_smart(
                context=context,
                chat_id=chat_id,
                stem_name="promo",
                caption=PROMO_CAPTION,
                reply_markup=get_guide_action_markup(),
            )

    except Exception as e:
        print(f"កំហុសក្នុង button_handler៖ {e}")
        await context.bot.send_message(
            chat_id=chat_id,
            text="⚠️ មានបញ្ហាក្នុងការផ្ញើឯកសារណែនាំ។",
        )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return
    await update.message.reply_text(
        text="""🆘 <b>ជំនួយ:</b>

ចុច /start ដើម្បីចាប់ផ្តើមប្រើប្រាស់បូត
ចុច /help ដើម្បីមើលសារជំនួយនេះឡើងវិញ

ប្រសិនបើអ្នកមានបញ្ហាបច្ចេកទេស សូមទាក់ទងផ្នែកសេវាអតិថិជន។""",
        parse_mode="HTML",
    )


if __name__ == "__main__":
    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_handler))

    print(f"🤖 បូត BK8 កំពុងដំណើរការពីថត៖ {BASE_DIR}")
    print("ចុច Ctrl+C ដើម្បីឈប់បូត")

    application.run_polling()
