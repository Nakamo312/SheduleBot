from io import BytesIO
from aiogram import types
from aiogram import Router
from kboards.inline import fonts_kb, shedule_kb, back
from utils.image_gen import generate_schedule_image
from .user_private import user_data 

buttons = Router()

@buttons.callback_query(lambda c : c.data == "load_bg")
async def load_bg(callback_query: types.CallbackQuery):
    user_id = callback_query.from_user.id
    await callback_query.bot.answer_callback_query(callback_query.id, "Загрузите фото для фона.")
    await callback_query.message.delete()

    user_data[user_id]["state"] = "loading_background"

    await callback_query.bot.send_message(user_id, "Пожалуйста, отправьте мне фотографию, которую хотите использовать в качестве фона.", reply_markup=back)

@buttons.callback_query(lambda c : c.data == "switch_font")
async def switch_font(callback_query: types.CallbackQuery):
    await callback_query.bot.answer_callback_query(callback_query.id, "Выберите шрифт:")
    await callback_query.message.delete()
    await callback_query.bot.send_message(callback_query.from_user.id, "Пожалуйста, выберите желаемый шрифт:", reply_markup=fonts_kb)

@buttons.callback_query(lambda c : c.data == "add-event")
async def add_event(callback_query: types.CallbackQuery):
    user_id = callback_query.from_user.id
    await callback_query.bot.answer_callback_query(callback_query.id, "Добавление мероприятия...")
    await callback_query.bot.send_message(user_id, "Пожалуйста напиши мероприятие которое хотите добавить в формате : HH:MM-HH:MM event_name", reply_markup=back)
    await callback_query.message.delete()
    user_data[user_id]["state"] = "adding_event"


@buttons.callback_query(lambda c : c.data == "generate")
async def generate(callback_query: types.CallbackQuery):
    user_id = callback_query.from_user.id
    await callback_query.bot.answer_callback_query(callback_query.id, "Генерация расписания...")
    await callback_query.message.delete()
    try:
        image = generate_schedule_image(user_data[user_id])
        bio = BytesIO()
        image.save(bio, 'PNG')
        bio.seek(0) 

        await callback_query.bot.send_photo(chat_id=user_id, photo=types.BufferedInputFile(bio.getvalue(), filename="schedule.png"), reply_markup=shedule_kb)
    except Exception as e:
        await callback_query.bot.send_message(chat_id=user_id, text=f"Произошла ошибка при генерации расписания: {e}", reply_markup=shedule_kb)

@buttons.callback_query(lambda c: c.data.startswith("font_"))
async def process_font_selection(callback_query: types.CallbackQuery):
    user_id = callback_query.from_user.id
    selected_font = callback_query.data.split("_")[1]

    await callback_query.bot.answer_callback_query(callback_query.id, f"Выбран шрифт: {selected_font}")
    await callback_query.message.delete()
    user_data[user_id]["selected_font"] = selected_font
    await callback_query.bot.send_message(user_id, "Шрифт успешно выбран!", reply_markup=shedule_kb)

@buttons.callback_query(lambda c: c.data == "back_to_schedule")
async def back_to_schedule(callback_query: types.CallbackQuery):
    user_id = callback_query.from_user.id
    await callback_query.bot.answer_callback_query(callback_query.id, "Возвращаемся к настройкам расписания")
    await callback_query.message.delete()
    user_data[user_id]["state"] = None
    await callback_query.bot.send_message(callback_query.from_user.id, "Настройки расписания:", reply_markup=shedule_kb)
