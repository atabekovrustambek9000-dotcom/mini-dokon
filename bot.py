from telebot import TeleBot, types

BOT_TOKEN = "8059390449:AAE4tmnJZNphODjcgp7DS8Ti4LkDeV-fRgs"  # 🔹 Shu yerga tokeningizni yozing
bot = TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    web_app = types.WebAppInfo(url="https://your-mini-shop.onrender.com")  # 🔹 Flask saytingiz manzili
    btn = types.KeyboardButton("🛍 Do‘konni ochish", web_app=web_app)
    markup.add(btn)
    bot.send_message(message.chat.id, "Assalomu alaykum!\nMini do‘konimizga xush kelibsiz 🛒", reply_markup=markup)

bot.polling()
