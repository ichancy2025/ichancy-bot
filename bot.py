import telebot
from telebot import types

TOKEN = '8296561612:AAGMkOQbMEzRWiL9K8KHHOr9qEOguqi5QGs'
bot = telebot.TeleBot(TOKEN)

# قائمة الأوامر الرئيسية
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🧾 إنشاء حساب", "💰 شحن رصيد", "💸 سحب رصيد")
    markup.add("🔗 رابط الموقع", "🆘 الدعم الفني")
    bot.send_message(message.chat.id, "مرحبًا بك في بوت سلطان اي تشانسي 👑\nاختر من القائمة:", reply_markup=markup)

# الردود حسب الزر المختار
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.text == "🧾 إنشاء حساب":
        bot.send_message(message.chat.id, "لإنشاء حساب جديد، ادخل إلى:\nhttps://www.ichancy.com/ar/register")
    elif message.text == "💰 شحن رصيد":
        bot.send_message(message.chat.id, "لطلب شحن رصيد، راسل الدعم:\n@Alsultansupport3\n\nأو استخدم رابط الشحن:\nhttps://www.ichancy.com/ar/deposit")
    elif message.text == "💸 سحب رصيد":
        bot.send_message(message.chat.id, "لطلب السحب، راسل الدعم:\n@Alsultansupport3\n\nأو استخدم رابط السحب:\nhttps://www.ichancy.com/ar/withdraw")
    elif message.text == "🔗 رابط الموقع":
        bot.send_message(message.chat.id, "📍 هذا هو الرابط المباشر:\nhttps://www.ichancy.com/ar")
    elif message.text == "🆘 الدعم الفني":
        bot.send_message(message.chat.id, "للتواصل مع الدعم الفني:\n@Alsultansupport3")
    else:
        bot.send_message(message.chat.id, "يرجى اختيار أمر من الأزرار.")

# تشغيل البوت
bot.polling()