
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

callback_queries = [ ]

row1 = [InlineKeyboardButton(text="Изменить шрифт", callback_data= "switch_font")]
row2 = [InlineKeyboardButton(text="Загрузить фон", callback_data="load_bg")]
row3 = [InlineKeyboardButton(text="Добавить мероприятие", callback_data="add-event")]
row4 = [InlineKeyboardButton(text="Сгенерировать", callback_data="generate")]
rows = [row1,row2, row3, row4]

shedule_kb = InlineKeyboardMarkup(inline_keyboard=rows)

row1 = [InlineKeyboardButton(text="Arial", callback_data="font_arial")]
row2 = [InlineKeyboardButton(text="Times New Roman", callback_data="font_times_new_roman")]
row3 = [InlineKeyboardButton(text="Comic Sans MS", callback_data="font_comic_sans_ms")]
row4 = [InlineKeyboardButton(text="Verdana", callback_data="font_verdana")]
row5 = [InlineKeyboardButton(text="Courier New", callback_data="font_courier_new")]
row6 = [InlineKeyboardButton(text="Calibri", callback_data="font_calibri")]  
row7 = [InlineKeyboardButton(text="Georgia", callback_data="font_georgia")]  
back_button = [InlineKeyboardButton(text="Назад", callback_data="back_to_schedule")] 

fonts_rows = [row1, row2, row3, row4, row5, row6, row7, back_button]
fonts_kb = InlineKeyboardMarkup(inline_keyboard=fonts_rows)
back_rows = [back_button]

back = InlineKeyboardMarkup(inline_keyboard=back_rows)