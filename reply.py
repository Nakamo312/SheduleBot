from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

start_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Рассписание")],
        [KeyboardButton(text="Помощь")],
        [KeyboardButton(text="Перезапуск бота")]
    ],
    resize_keyboard=True,
    input_field_placeholder='Выберите действие'
)

