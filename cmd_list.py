
from aiogram.types import BotCommand

private = [
    BotCommand(command='start', description='начать работу с ботом'),
    BotCommand(command='help', description='помощь'),
]

messages = {"Рассписание" : lambda *args : args,
            "Помощь": lambda *args : args
}
    