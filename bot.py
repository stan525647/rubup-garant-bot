import telebot

TOKEN = "9016873320:AAEFet9RBSeQbdZOA1OIYVHYkfPb_fd5_oM"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Я бот-гарант.")

bot.polling(none_stop=True)
