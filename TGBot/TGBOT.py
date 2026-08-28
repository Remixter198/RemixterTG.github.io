from telebot import TeleBot

from telebot.types import ReplyKeyboardMarkup, KeyboardButton
TOKEN = "8919315701:AAET94KuSEKHkr7I5grkUpUz-B8DZ2g7WbM"

bot = TeleBot(TOKEN)

Schedule = {
  "Понедельник": "1. Алгебра\n2. Алгебра\n3. Биология\n4. Физика\n5. История",
  "Вторник": "1. Геометрия\n2. ОБЖ\n3. Обществознание\n4. Информатика\n5. Русский язык",
  "Среда": "1. Вероятность и Статистика\n2. Биология\n3. Литература\n4. Геометрия\n5. Физра",
  "Четверг": "1. География\n2. Литература\n3. Алгебра\n4. Русский язык\n5. Физика",
  "Пятница": "1. История\n2. Английский язык\n3. Химия\n4. Физра\n5. Информатика",
  "Суббота": "1. Геометрия\n2. Английский язык\n3. Химия\n4. География\n5. Русский язык"
}
@bot.message_handler(commands=["start"])
def first_message(message):
  markup = ReplyKeyboardMarkup(row_width=6)
  for day in Schedule.keys():
    button = KeyboardButton(day)
    markup.add(button)
  bot.send_message(message.chat.id, "Выбери день недели", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text in Schedule.keys())
def schedule(message):
  Day = message.text
  lessons = Schedule[Day]
  bot.send_message(message.chat.id, f"Расписание на {Day}:\n{lessons}")

bot.infinity_polling()