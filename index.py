import telebot
from config import TgApiToken

API_TOKEN = TgApiToken

bot = telebot.TeleBot(API_TOKEN)

todos = dict()

HELP = '''
Список доступных команд:
* - /start
* - /add
'''

# добавление задачи в список
def add_todo(date, task):
    date = date.lower() # к одному регистру
    if todos.get(date) is not None:
        todos[date].append(task)
    else:
        todos[date] = [task]

# предобработка задачи
@bot.message_handler(commands=['add'])
def add(message):
    _, date, tail = message.text.split(maxsplit=2)
    task = ' '.join([tail])
    add_todo(date, task)
    bot.send_message(message.chat.id, f'Задача {task} добавлена на дату {date}')

# Обработчик /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f""" Привет! Я NeedToDo-бот {HELP}""")

# список задач
@bot.message_handler(commands=['checklist'])
def checklist(message):
    date = message.text.spli()[1].lower()   # извдекает дату из запроса, например для /print Сегодня возьмёт "Сегодня" и переведёт в "сегодня"
    if date in todos:
        tasks = ''
        for task in todos[date]:
            tasks += f'[] {task}\n'
        else:
            tasks = 'Такой даты нет'
    bot.send_message(message.chat.id, tasks)


# Повторяет сообщение
@bot.message_handler(content_types=['text'])
def echo(message):
    bot.send_message(message.chat.id, message.text)

bot.infinity_polling(none_stop=True)