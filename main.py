import telebot
import phonenumbers
from phonenumbers import geocoder, carrier, timezone, phonenumberutil

# التوكن الخاص بك
TOKEN = "8670105321:AAHxD1-RJdhKR4-GXLgzA4S0V69xyMddYcQ"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_msg = (
        "ابعت الرقم بس يبني.. 🍷\n"
        "ورَاقَبّ مِـوُوُدُيّ آلَحًـآآآآآآڪمِ وُهِوُ بّـجَـيّبّـلَكَ آجَـلَ آلَضـحًـيّهِ 🔥"
    )
    bot.reply_to(message, welcome_msg)

@bot.message_handler(func=lambda message: True)
def track_number(message):
    text = message.text.strip()
    
    # إضافة علامة الزائد تلقائياً لو مش موجودة
    if not text.startswith('+'):
        text = '+' + text

    try:
        parsed_number = phonenumbers.parse(text, None)
        
        if not phonenumbers.is_valid_number(parsed_number):
            bot.reply_to(message, "الرقم ده مش شغال أو ناقص.. ابعت رقم حقيقي يا بابا.")
            return

        # سحب البيانات
        country = geocoder.description_for_number(parsed_number, "ar")
        operator = carrier.name_for_number(parsed_number,
