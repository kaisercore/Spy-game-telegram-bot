from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup)
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder


main = ReplyKeyboardMarkup(keyboard = [
    [KeyboardButton(text = 'Меню')]
],
                           resize_keyboard = True,
                           input_field_placeholder = 'Ну напиши что нибудь')

button_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Играть', callback_data='launch'), InlineKeyboardButton(text='Поменять режим', callback_data='change_mode')],
    [InlineKeyboardButton(text='Количество шпионов', callback_data='change_count_spy')]
])


async def get_mode_button(current_mode : str):
    builder = InlineKeyboardBuilder()
    
    modes = [('Обычный','normal'), ('Ложный мирный', 'false')]
    
    for name, mode in modes:
        if current_mode == mode:
            text = f"{name} (используется)"
        else:
            text = f"{name}"
            
        builder.button(text=text, callback_data=f'set_mode_{mode}')
        
    builder.button(text="Справочник" , callback_data='more_mode_info')
    builder.button(text="Назад в меню", callback_data='menu')
    
    return builder.adjust(1).as_markup()

async def more_detail_about_mode():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Назад к выбору режимов" , callback_data='change_mode')]
    ])
    
async def start_game():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Начать игру", callback_data="start_game")],
        [InlineKeyboardButton(text="Выбрать количество шпионов", callback_data="change_count_spy")],
        [InlineKeyboardButton(text="Добавить игроков", callback_data="menu_add_player")],
        [InlineKeyboardButton(text="Удалить игроков", callback_data="menu_delete_player")],
        [InlineKeyboardButton(text="Назад в меню", callback_data="menu")]
    ])
    
async def stop_adding_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛑 Остановить добавление", callback_data="stop_adding")]
    ])
    
async def delete_player_button(player_list : list):
    builder = InlineKeyboardBuilder()
    
    if player_list:
        for name in player_list:
            builder.button(text=f"{name}", callback_data=f"delete_player_{name}")
            
    builder.button(text="Вернуться ➡️" , callback_data="back_to_menu_game")
    
    return builder.adjust(2).as_markup()

async def get_spy_count_keyboard(max_spy : int, current_spy : int = 0, back_callback : str = "back_to_menu_game"):
    builder = InlineKeyboardBuilder()
    
    for i in range(1,max_spy+1):
        text = f"✅ {i}" if i == current_spy else f"{i}"
        builder.button(text=text, callback_data=f'set_spy_{i}')
    if current_spy == 0: 
        text ="✅ Рандомное число шпионов"
    else:
        text = "Рандомное число шпионов"
        
    builder.button(text= text, callback_data="set_random_count_spy")
    builder.button(text="⬅️ Назад", callback_data=back_callback)
        
    builder.adjust(3,1,1)
    return builder.as_markup()

button_start = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Передать', callback_data='next')]
])
        
async def next_button(index : int ):
    builder = InlineKeyboardBuilder()
    
    if index > 0:
        builder.button(text="Вернуться назад", callback_data="back")
        
    builder.button(text="Следующий игрок", callback_data="next")
    return builder.adjust(2).as_markup()

endgame = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Завершить игру', callback_data='game_over')]
])

back_to_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Вернуться в меню ➡️" , callback_data="back_to_menu_game")]
])