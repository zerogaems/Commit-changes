import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

import os
TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

# قاعدة البيانات (تأكد من عدم حذف أي فاصلة أو قوس)
database = {
    "year_1_sem_1": [
        {"name": "ري1", "url": "https://t.me/telegram"}, {"name": "فيزيا", "url": "https://t.me/telegram"},
        {"name": "تقانة", "url": "https://t.me/telegram"}, {"name": "خوارزميات", "url": "https://t.me/telegram"},
        {"name": "لغة1", "url": "https://t.me/telegram"}, {"name": "حماية بيئة", "url": "https://t.me/telegram"},
        {"name": "لغة عربية", "url": "https://t.me/telegram"}
    ],
    "year_1_sem_2": [
        {"name": "ري2", "url": "https://t.me/telegram"}, {"name": "ميكانيك", "url": "https://t.me/telegram"},
        {"name": "برمجة", "url": "https://t.me/telegram"}, {"name": "لغة2", "url": "https://t.me/telegram"},
        {"name": "اسس كهربا", "url": "https://t.me/telegram"}, {"name": "صحة عامة", "url": "https://t.me/telegram"},
        {"name": "مادة إضافية", "url": "https://t.me/telegram"}
    ],
    "year_2_sem_1": [
        {"name": "ري3", "url": "https://t.me/telegram"}, {"name": "برمجة غرضية", "url": "https://t.me/telegram"},
        {"name": "الكترون", "url": "https://t.me/telegram"}, {"name": "دارات", "url": "https://t.me/telegram"},
        {"name": "بنى", "url": "https://t.me/telegram"}, {"name": "لغة3", "url": "https://t.me/telegram"},
        {"name": "تصميم", "url": "https://t.me/telegram"}
    ],
    "year_2_sem_2": [
        {"name": "ري4", "url": "https://t.me/telegram"}, {"name": "تمثيلية", "url": "https://t.me/telegram"},
        {"name": "مضخمات", "url": "https://t.me/telegram"}, {"name": "اقتصاد", "url": "https://t.me/telegram"},
        {"name": "انتشار", "url": "https://t.me/telegram"}, {"name": "اشارات", "url": "https://t.me/telegram"},
        {"name": "لغة4", "url": "https://t.me/telegram"}
    ],
    "year_3_sem_1": [
        {"name": "رقمية", "url": "https://t.me/telegram"}, {"name": "بنية حاسب", "url": "https://t.me/telegram"},
        {"name": "قياسات", "url": "https://t.me/telegram"}, {"name": "دارات منطقية", "url": "https://t.me/telegram"},
        {"name": "معالجة اشارة", "url": "https://t.me/telegram"}, {"name": "دارات الكترونية", "url": "https://t.me/telegram"},
        {"name": "نظرية الاحتمالات", "url": "https://t.me/telegram"}
    ],
    "year_3_sem_2": [
        {"name": "دارات متكاملة", "url": "https://t.me/telegram"}, {"name": "معلومات وترميز", "url": "https://t.me/telegram"},
        {"name": "الرسم والتصميم", "url": "https://t.me/telegram"}, {"name": "المعالجة", "url": "https://t.me/telegram"},
        {"name": "تحكم آلي", "url": "https://t.me/telegram"}, {"name": "امواج مكروية", "url": "https://t.me/telegram"},
        {"name": "تراسل", "url": "https://t.me/telegram"}
    ]
}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = InlineKeyboardMarkup()
    for i in range(1, 4):
        markup.add(InlineKeyboardButton(f"السنة {i}", callback_data=f"year_{i}"))
    bot.reply_to(message, "أهلاً بالمهندس يوسف، اختر السنة:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    bot.answer_callback_query(call.id)
    if call.data == "back_to_main":
        markup = InlineKeyboardMarkup()
        for i in range(1, 4):
            markup.add(InlineKeyboardButton(f"السنة {i}", callback_data=f"year_{i}"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text="اختر السنة:", reply_markup=markup)
    
    elif call.data.startswith('year_'):
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("الفصل الأول", callback_data=f"{call.data}_sem_1"))
        markup.add(InlineKeyboardButton("الفصل الثاني", callback_data=f"{call.data}_sem_2"))
        markup.add(InlineKeyboardButton("🏠 الرئيسية", callback_data="back_to_main"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text="اختر الفصل:", reply_markup=markup)
    
    elif "_sem_" in call.data:
        markup = InlineKeyboardMarkup()
        for mat in database.get(call.data, []):
            markup.add(InlineKeyboardButton(mat["name"], url=mat["url"]))
        year_part = call.data.split('_sem_')[0]
        markup.add(InlineKeyboardButton("🔙 رجوع", callback_data=year_part))
        markup.add(InlineKeyboardButton("🏠 الرئيسية", callback_data="back_to_main"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text="إليك المواد:", reply_markup=markup)

print("البوت يعمل!")
bot.infinity_polling(timeout=60, long_polling_timeout=60)
