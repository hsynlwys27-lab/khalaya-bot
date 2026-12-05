import telebot

TOKEN = 
9059135635:AAFP-ST_nyF4DVJBFZxPqC4QIrIfu-pvI8A
ADMIN_ID =1590827282

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "هلا بيك ببوت خلايا الاحياء 🧬\n\nللسادس العلمي - احياء\n\nدز /malzma1 حتى تاخذ ملزمة الفصل الاول\nدز /mulakhas حتى تاخذ الملخص\nدز /asila حتى تاخذ اسئلة وزارية\n\nواذا عندك سؤال دزه هنا مباشرة\n\nقناتنا: https://t.me/h_48li")

@bot.message_handler(commands=['malzma1', 'mulakhas', 'asila'])
def files(message):
    bot.send_message(message.chat.id, "تدلل، الملف راح يوصلك هسه 👇")

@bot.message_handler(content_types=['text', 'photo', 'voice', 'document', 'video'])
def forward_to_teacher(message):
    if message.chat.id == ADMIN_ID:
        return
    bot.send_message(ADMIN_ID, f"📩 رسالة جديدة من طالب: {message.from_user.first_name}")
    bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
    bot.send_message(message.chat.id, "وصلت رسالتك للاستاذ ✅")

bot.infinity_polling()
