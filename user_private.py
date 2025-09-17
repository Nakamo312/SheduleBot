
from aiogram.filters import CommandStart, or_f, Command
from aiogram import Router, types
from common.cmd_list import private
from aiogram.utils.formatting import as_marked_section, Bold
from kboards.reply import start_kb
from kboards.inline import shedule_kb, back
from aiogram.enums import ContentType
import re
user_private = Router()
response: list = None
user_data = {}

def is_photo(message: types.Message) -> bool:
    return message.content_type == ContentType.PHOTO

def is_text(message: types.Message) -> bool:
    return message.text is not None

@user_private.message(CommandStart())
async def start_cmd(message: types.Message):
    text = as_marked_section(Bold("Вот мой доступный на данный моент функционал:"),
                             "/shedule рассписание",
                              marker="▫️")
    await message.answer(f"Привет! Я бот с рассписанием! \n\n {text.as_html()}", reply_markup=start_kb)


@user_private.message(or_f(Command('shedule'),lambda msg: msg.text is not None and msg.text.lower() == "рассписание"))
async def shedule_cmd(message: types.Message):
    await message.answer(f"Настройки рассписания: ", reply_markup=shedule_kb)
    user_id = message.from_user.id
    if user_id not in user_data:
        user_data[user_id] = {
            "background_image": None,
            "selected_font": "Arial",
            "events": [],
            "state": None
        }

@user_private.message(lambda msg: msg.text is not None and msg.text.lower() == "помощь")
async def help_cmd(message: types.Message):
    await message.answer("Здесь будет текст помощи.")

@user_private.message(or_f(Command('restart'),lambda msg: msg.text is not None and msg.text.lower() == "перезапуск бота"))
async def restart_handler(message: types.Message):
    user_id = message.from_user.id
    user_data[user_id] = {
        "background_image": None,
        "selected_font": "arial.ttf",
        "font_color": (255, 255, 255), 
        "events": [],
        "state": None
    }
    text = as_marked_section(Bold("Вот мой доступный на данный моент функционал:"),
                             "/shedule рассписание",
                              marker="▫️")

    await message.answer(f"Привет! Я бот с рассписанием! \n\n {text.as_html()}", reply_markup=start_kb)
    

@user_private.message(is_photo)
async def process_photo(message: types.Message):
    user_id = message.from_user.id
    if user_id in user_data and user_data[user_id]["state"] == "loading_background":
        try:
            photo = message.photo[-1]
            file_id = photo.file_id
            file_info = await message.bot.get_file(file_id)
            downloaded_file = await message.bot.download_file(file_info.file_path)
            image_bytes = downloaded_file.read()

            file_name = f"background_{user_id}.jpg"
            with open(file_name, 'wb') as new_file:
                new_file.write(image_bytes)

            user_data[user_id]["background_image"] = file_name
            await message.reply(f"Фон успешно загружен!", reply_markup=shedule_kb)
            user_data[user_id]["state"] = None
        except Exception as e:
            await message.reply(f"Произошла ошибка при обработке фотографии: {e}")
            user_data[user_id]["state"] = None
    else:
        await message.reply("Чтобы загрузить фон, нажмите кнопку 'Загрузить фон'.")


@user_private.message(is_text)
async def handle_text(message: types.Message):
    user_id = message.from_user.id
    if user_id in user_data and user_data[user_id]["state"] == "adding_event":
        event_text = message.text
        try:
            lines = event_text.splitlines()
            added_events = []  
            for line in lines:
                line = line.strip()  
                if not line:  
                    continue

                event_pattern = re.compile(r'(\d{2}:\d{2}(?:-\d{2}:\d{2})?)?\s*(.+)')
                event_match = event_pattern.match(line)  

                if not event_match:
                    await message.reply(f"Некорректный формат для строки: '{line}'. Используйте формат HH:MM-HH:MM event_name или HH:MM event_name", reply_markup=back)
                    continue  

                time_range, event_name = event_match.groups() 
                try:
                    if time_range:
                        if '-' in time_range:
                            start_time, end_time = time_range.split('-')
                        else:
                            start_time = time_range
                            end_time = None

                        if not re.match(r'^\d{2}:\d{2}$', start_time):
                            await message.reply(f"Некорректный формат времени для события '{event_name}'.  Используйте HH:MM или HH:MM-HH:MM.")
                            continue 
                    else:
                        start_time = None
                        end_time = None


                    event = {"name": event_name, "start_time": start_time, "end_time": end_time}
                    user_data[user_id]["events"].append(event)
                    added_events.append(f"'{event_name}' ({time_range})")


                except ValueError as e:
                    await message.reply(f"Некорректный формат времени для события '{event_name}'. Пожалуйста, используйте формат HH:MM или HH:MM-HH:MM, ошибка: {e}")

            if added_events:
                await message.reply(f"Мероприятия успешно добавлены! Напишите следующее событие или нажмите кнопку 'Назад'.", reply_markup=back)
            else:
                await message.reply("Не удалось добавить ни одного события. Пожалуйста, проверьте формат.", reply_markup=back)


        except Exception as e:
            print(f"Ошибка при обработке событий: {e}")
            await message.reply(f"Ошибка при обработке событий: {e}", reply_markup=back)

    else:
      await message.reply("Некорректный формат или вы не находитесь в режиме добавления событий.", reply_markup=start_kb)
