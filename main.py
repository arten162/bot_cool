import telebot
bot = telebot.TeleBot("7953748450:AAEf-f399eWbWjpLPi-Y5G5r8YTaPZ4Q5uw")



@bot.message_handler(commands=['start'])
def send_hello(message):
    bot.reply_to(message, 'Привет, я тёма бот')
    
# 1)обработчик типа сообщения
@bot.message_handler(content_types=['sticker']) # ['audio', 'photo', 'voice', 'video', 'document', 'text', 'location', 'contact', 'sticker']
def answer_sticker(message):
    bot.reply_to(message, 'Ого, классный стикер.')

# 2)обработчик с собственным критерием
@bot.message_handler(func=lambda message:True) 
def answer_sticker(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()
