import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler, MessageHandler, ConversationHandler, ContextTypes, filters

BOT_TOKEN = "8903200186:AAGsNJtJI25sq7kjTFWXZqlYn9pQyBZ3Vp8"
ADMIN_ID  = -5230476694

logging.basicConfig(format="%(asctime)s | %(levelname)s | %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

FIO, LICENSE, EXPERIENCE, DIRECTION, REGION, DISTRICT, PHONE, USERNAME, ONLINE, WORKTIME, BIO = range(11)

LOYIHA_TEXT = (
    "\u2501"*19 + "\n\n"
    "\u2696\ufe0f \"Adolat Online\" \u2014\n"
    "ISHONCH PRIME MChJ tomonidan ishlab chiqilayotgan LegalTech raqamli platforma hisoblanadi.\n\n"
    "\U0001f3e2 MChJ: ISHONCH PRIME MChJ\n"
    "\U0001f464 Asoschi: Abdaliyev Shermat Mamadaliyevich\n"
    "\U0001f464 Direktor: Rahimova Nargiza Otaxonovna\n\n"
    "\u2501"*19 + "\n\n"
    "\U0001f3af PLATFORMA MAQSADI\n\n"
    "\u2022 Fuqarolarga huquqiy axborot berish\n"
    "\u2022 Murojaatlarni qabul qilish\n"
    "\u2022 Advokatlarga yonaltirish\n"
    "\u2022 Raqamli huquqiy muhit yaratish\n\n"
    "\u2501"*19 + "\n\n"
    "\u2696\ufe0f PLATFORMA QANDAY ISHLAYDI\n\n"
    "Platforma fuqaro va advokat ortasida qonuniy va shaffof raqamli vositachilik xizmatini amalga oshiradi.\n\n"
    "\U0001f4cc Advokat mustaqil faoliyat yuritadi.\n"
    "\U0001f4cc Xizmat narxini advokatning ozi belgilaydi.\n"
    "\U0001f4cc Platforma vositachilik uchun komissiya asosida ishlaydi.\n\n"
    "\u2501"*19 + "\n\n"
    "\U0001f54c SHARIAT MUVOFIQLIGI\n\n"
    "Ozbekiston Respublikasi Musulmonlar idorasi Fatvo markazining rasmiy javob xatiga kora, "
    "platformaning hozirgi ishlash mexanizmi shariatga muvofiq va joiz deb topilgan.\n\n"
    "\u2501"*19 + "\n\n"
    "\U0001f680 HOZIRGI HOLAT\n\n"
    "Platforma hozirda MVP test bosqichida ishlamoqda.\n\n"
    "\u2501"*19 + "\n\n"
    "\U0001f4e9 ALOQA: @Adolat_Onlain_Uz"
)

def main_menu():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("\U0001f4dc Loyiha haqida")],
         [KeyboardButton("\u2696\ufe0f Advokat sifatida royxatdan otish")]],
        resize_keyboard=True,
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! \u2696\ufe0f Adolat Online botiga xush kelibsiz.\n\nQuyidagi bolimlardan birini tanlang \U0001f447",
        reply_markup=main_menu(),
    )

async def loyiha_haqida(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(LOYIHA_TEXT, reply_markup=main_menu())

async def anketa_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "\u2705 Advokat anketa boshlandi.\n\n\u274c Bekor qilish: /bekor\n\n"
        + "\u2501"*19 + "\n"
        "1\ufe0f\u20e3  F.I.O (toliq ism-sharif)ni kiriting:",
        reply_markup=ReplyKeyboardRemove(),
    )
    return FIO

async def get_fio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["fio"] = update.message.text
    await update.message.reply_text("2\ufe0f\u20e3  Litsenziya raqamini kiriting:")
    return LICENSE

async def get_license(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["license"] = update.message.text
    await update.message.reply_text("3\ufe0f\u20e3  Ish tajribasi (necha yil):")
    return EXPERIENCE

async def get_experience(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["experience"] = update.message.text
    await update.message.reply_text("4\ufe0f\u20e3  Yonalish (masalan: Jinoiy huquq, Fuqarolik huquqi...):")
    return DIRECTION

async def get_direction(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["direction"] = update.message.text
    await update.message.reply_text("5\ufe0f\u20e3  Viloyatni kiriting:")
    return REGION

async def get_region(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["region"] = update.message.text
    await update.message.reply_text("6\ufe0f\u20e3  Tuman / Shahарni kiriting:")
    return DISTRICT

async def get_district(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["district"] = update.message.text
    await update.message.reply_text("7\ufe0f\u20e3  Telefon raqamingizni kiriting:\n(masalan: +998901234567)")
    return PHONE

async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["phone"] = update.message.text
    await update.message.reply_text("8\ufe0f\u20e3  Telegram usernamingizni kiriting:\n(masalan: @username)")
    return USERNAME

async def get_username(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["tg_username"] = update.message.text
    await update.message.reply_text(
        "9\ufe0f\u20e3  Onlayn ishlaya olasizmi?",
        reply_markup=ReplyKeyboardMarkup([["\u2705 Ha", "\u274c Yoq"]], resize_keyboard=True, one_time_keyboard=True),
    )
    return ONLINE

async def get_online(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["online"] = update.message.text
    await update.message.reply_text(
        "\U0001f51f  Ish vaqtini kiriting:\n(masalan: Du-Ju 09:00-18:00)",
        reply_markup=ReplyKeyboardRemove(),
    )
    return WORKTIME

async def get_worktime(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["worktime"] = update.message.text
    await update.message.reply_text("1\ufe0f\u20e31\ufe0f\u20e3  Ozingiz haqingizda qisqacha malumot yozing:")
    return BIO

async def get_bio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["bio"] = update.message.text
    d = context.user_data
    user = update.effective_user

    await update.message.reply_text(
        "\u2501"*19 + "\n\u2705 Anketangiz qabul qilindi!\n\nTez orada moderator siz bilan boglanadi. \U0001f64f\n" + "\u2501"*19,
        reply_markup=main_menu(),
    )

    admin_msg = (
        "\U0001f4cb YANGI ADVOKAT ANKETA\n"
        + "\u2501"*19 + "\n"
        f"\U0001f464 F.I.O: {d.get(chr(102)+chr(105)+chr(111),chr(8212))}\n"
        f"\U0001f4c4 Litsenziya: {d.get(chr(108)+chr(105)+chr(99)+chr(101)+chr(110)+chr(115)+chr(101),chr(8212))}\n"
        f"\U0001f4c5 Tajriba: {d.get(chr(101)+chr(120)+chr(112)+chr(101)+chr(114)+chr(105)+chr(101)+chr(110)+chr(99)+chr(101),chr(8212))} yil\n"
        f"\u2696\ufe0f Yonalish: {d.get(chr(100)+chr(105)+chr(114)+chr(101)+chr(99)+chr(116)+chr(105)+chr(111)+chr(110),chr(8212))}\n"
        f"\U0001f5fa Viloyat: {d.get(chr(114)+chr(101)+chr(103)+chr(105)+chr(111)+chr(110),chr(8212))}\n"
        f"\U0001f3d9 Tuman/Shahar: {d.get(chr(100)+chr(105)+chr(115)+chr(116)+chr(114)+chr(105)+chr(99)+chr(116),chr(8212))}\n"
        f"\U0001f4de Telefon: {d.get(chr(112)+chr(104)+chr(111)+chr(110)+chr(101),chr(8212))}\n"
        f"\u2708\ufe0f Telegram: {d.get(chr(116)+chr(103)+chr(95)+chr(117)+chr(115)+chr(101)+chr(114)+chr(110)+chr(97)+chr(109)+chr(101),chr(8212))}\n"
        f"\U0001f4bb Onlayn: {d.get(chr(111)+chr(110)+chr(108)+chr(105)+chr(110)+chr(101),chr(8212))}\n"
        f"\U0001f550 Ish vaqti: {d.get(chr(119)+chr(111)+chr(114)+chr(107)+chr(116)+chr(105)+chr(109)+chr(101),chr(8212))}\n"
        f"\U0001f4dd Qisqacha: {d.get(chr(98)+chr(105)+chr(111),chr(8212))}\n"
        + "\u2501"*19 + "\n"
        f"\U0001f194 Telegram ID: {user.id}"
    )

    try:
        await context.bot.send_message(chat_id=ADMIN_ID, text=admin_msg)
    except Exception as e:
        logger.error(f"Xato: {e}")

    context.user_data.clear()
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("\u274c Anketa bekor qilindi.", reply_markup=main_menu())
    return ConversationHandler.END

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Iltimos, quyidagi tugmalardan foydalaning \U0001f447", reply_markup=main_menu())

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    conv = ConversationHandler(
        entry_points=[MessageHandler(filters.Regex("^\u2696\ufe0f Advokat sifatida royxatdan otish$"), anketa_start)],
        states={
            FIO:        [MessageHandler(filters.TEXT & ~filters.COMMAND, get_fio)],
            LICENSE:    [MessageHandler(filters.TEXT & ~filters.COMMAND, get_license)],
            EXPERIENCE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_experience)],
            DIRECTION:  [MessageHandler(filters.TEXT & ~filters.COMMAND, get_direction)],
            REGION:     [MessageHandler(filters.TEXT & ~filters.COMMAND, get_region)],
            DISTRICT:   [MessageHandler(filters.TEXT & ~filters.COMMAND, get_district)],
            PHONE:      [MessageHandler(filters.TEXT & ~filters.COMMAND, get_phone)],
            USERNAME:   [MessageHandler(filters.TEXT & ~filters.COMMAND, get_username)],
            ONLINE:     [MessageHandler(filters.TEXT & ~filters.COMMAND, get_online)],
            WORKTIME:   [MessageHandler(filters.TEXT & ~filters.COMMAND, get_worktime)],
            BIO:        [MessageHandler(filters.TEXT & ~filters.COMMAND, get_bio)],
        },
        fallbacks=[CommandHandler("bekor", cancel)],
    )
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex("^\U0001f4dc Loyiha haqida$"), loyiha_haqida))
    app.add_handler(conv)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown))
    logger.info("\u2705 Bot ishga tushdi!")
    app.run_polling()

if __name__ == "__main__":
    main()
