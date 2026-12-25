from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

import app.func_spy as fc 
from app.Class_spy import Game
import config

class GameRegistration(StatesGroup):
    waiting_for_player_name = State()
class AdminStates(StatesGroup):
    waiting_for_user_id = State()

import app.keyboards as kb

active_games = {}
router = Router()

def apply_spy_generate(game: Game):
    game.generate_count_spy()   

async def show_menu(event: CallbackQuery | Command | Message, state: FSMContext = None):
    text = (
        "✨ <b>Главное меню</b>\n\n"
        "Добро пожаловать в игру <b>«Шпион»</b>! 🕵️‍♂️\n"
        "Выберите нужное действие с помощью кнопок ниже:"
    )
    await fc.tumbler_game_status(status="off", id=event.from_user.id)
    
    if state:
        await state.clear()
        
    if isinstance(event, CallbackQuery):
        await event.message.edit_text(text, parse_mode="HTML", reply_markup=kb.button_menu)
        await event.answer()
    else:
        await event.answer(text, parse_mode="HTML", reply_markup=kb.button_menu)


# Функция обработки ввода игрока
async def process_player_name(message: Message, state: FSMContext):
    user_id = str(message.from_user.id)
    player_name = message.text.strip()
    data = await fc.get_player_data()
    
    if user_id not in data:
        return
    
    player_list = data[user_id]['player_list'] 
    
    # Проверка на дубликаты
    if player_name in player_list:
        await message.answer(
            f"⚠️ Игрок с именем <b>{player_name}</b> уже есть в списке!\n\n"
            f"Пожалуйста, введите <b>другое имя</b> для {len(player_list) + 1}-го игрока:",
            parse_mode="HTML",
            reply_markup=await kb.stop_adding_keyboard()
        )
        return 

    player_list.append(player_name)
    await fc.dump_player_data(data=data)
    
    if len(player_list) >= config.MAXSIZE_PLAYER:
        await state.clear()
        
        game = Game(user_id)
        game.set_player_list(player_list)
        
        apply_spy_generate(game=game)
        active_games[user_id] = game
        
        await message.answer(
            f"🎉 <b>Достигнут максимум игроков!</b>\n\n"
            f"👥 Всего игроков: <b>{len(game.list_player)}</b>\n"
            f"🕵️ Шпионов в игре: <b>{game.count_spy}</b>",
            parse_mode="HTML",
            reply_markup=await kb.start_game()
        )
        return
    
    # Запрос следующего игрока
    await message.answer(
        f"✅ Игрок <b>{player_name}</b> успешно добавлен ({len(player_list)}/{config.MAXSIZE_PLAYER}).\n\n"
        f"✍️ Введите имя для <b>{len(player_list) + 1}-го игрока</b>:",
        parse_mode="HTML",
        reply_markup=await kb.stop_adding_keyboard()
    )


# Команды
@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 <b>Привет!</b> Я бот для увлекательной игры <b>«Шпион»</b>.\n\n"
        "🎯 Вас ждут разные темы, режимы и весело проведенное время в компании.\n"
        "📖 Чтобы посмотреть список команд, введите /help",
        parse_mode="HTML",
        reply_markup=kb.main
    )
    
@router.message(Command('help'))
async def help_menu(message: Message):
    await message.answer(
        "🛠 <b>Справка по командам:</b>\n\n"
        "• /start — Перезапуск бота\n"
        "• /menu — Открыть главное меню\n"
        "• /help — Показать список команд",
        parse_mode="HTML"
    )
    
@router.message(Command('menu'))
async def command_menu(message: Message):
    await show_menu(message)

@router.message(Command('show_game_spy_status'))
async def show_game_spy_status(message: Message, state: FSMContext):
    user_id = str(message.from_user.id)
    if user_id != str(config.ADMINID): # Убедись, что типы совпадают (строка/число)
        await message.answer("⚠️ У вас нет прав доступа к этой команде.")
        return

    # Переводим админа в состояние ожидания ввода ID
    await state.set_state(AdminStates.waiting_for_user_id)
    await message.answer(
        "🔍 <b>Режим проверки игры</b>\n\n"
        "Введите <b>Telegram ID</b> пользователя, чью активную игру хотите проверить:",
        parse_mode="HTML"
    )

@router.message(AdminStates.waiting_for_user_id, F.text)
async def process_check_user_game(message: Message, state: FSMContext):
    target_user_id = message.text.strip()
    await state.clear()  # Сразу сбрасываем состояние

    if target_user_id not in active_games:
        await message.answer(f"❌ Активная игра для пользователя с ID <code>{target_user_id}</code> не найдена в памяти.", parse_mode="HTML")
        return

    game = active_games[target_user_id]
    
    # Формируем отчет по игре этого пользователя
    text = f"📊 <b>Статус игры игрока {target_user_id}:</b>\n\n"
    text += f"📂 Тема: <b>{game.theme}</b>\n"
    text += f"🔑 Секретное слово: <b>{game.secret_word}</b>\n\n"
    
    for player_name, info in game.dict_player.items():
        role_icon = "🕵️‍♂️" if info["role"] == "spy" else "👤"
        role_name = "Шпион" if info["role"] == "spy" else "Мирный"
        word_info = f" (слово: <i>{info['word']}</i>)" if game.mode == "false" and info["role"] == "spy" else ""
        text += f"{role_icon} <b>{player_name}</b> — {role_name}{word_info}\n"

    await message.answer(text, parse_mode="HTML")
    
    
 
# Обработчики текста
@router.message(F.text.lower() == 'меню')
async def text_menu(message: Message):
    await show_menu(message)
   
@router.message((F.text.lower() == 'что нибудь') | (F.text.lower() == 'что-нибудь') | (F.text.lower() == 'что - нибудь'))
async def pasxalka_find(message: Message):
    await message.answer("🎉 Поздравляю! Вы нашли секретную пасхалку и буквально восприняли фразу «написать что-нибудь»! 😉")
  
@router.message(GameRegistration.waiting_for_player_name, F.text)
async def add_player_mess(message: Message, state: FSMContext):
    await process_player_name(message, state)
    



# Обработчики callback  
@router.callback_query(F.data == 'menu')
async def call_menu(callback: CallbackQuery):
    await show_menu(callback)
    

@router.callback_query(F.data == "launch")
async def start_collection(callback: CallbackQuery, state: FSMContext):
    user_id = str(callback.from_user.id)
    data = await fc.get_player_data()
    
    if user_id not in data:
        data[user_id] = {
            'game_status': 'off',
            'player_list': []
        }
    await fc.dump_player_data(data=data)
    
    data = await fc.get_player_data()
    if data[user_id]['game_status'] == 'on':
        await callback.message.answer("⚠️ У вас уже есть активная запущенная игра!")
        await callback.answer()
        return
    
    data[user_id]["game_status"] = "on"
    await fc.dump_player_data(data=data)
    
    player_list = data[user_id]["player_list"]

    if len(player_list) == 0:
        await state.update_data(players=[])
        await state.set_state(GameRegistration.waiting_for_player_name)
        await callback.message.edit_text(
            "👥 <b>Игроков в базе пока нет.</b>\n\n✍️ Введите имя для <b>1-го игрока</b>:",
            parse_mode="HTML",
        )
        await callback.answer()
    elif len(player_list) < config.MINSIZE_PLAYER:
        await state.set_state(GameRegistration.waiting_for_player_name)
        await callback.message.edit_text(
            f"⚠️ <b>В списке слишком мало игроков.</b>\n\n✍️ Введите имя для <b>{len(player_list) + 1}-го игрока</b>:",
            parse_mode="HTML",
        )
        await callback.answer()
    else:
        if user_id not in active_games:
            game = Game(user_id)
            active_games[user_id] = game
        game = active_games[user_id]
        game.set_player_list(player_list)
        
        apply_spy_generate(game)
        
        await callback.message.edit_text(
            f"📋 <b>Настройка лобби:</b>\n\n"
            f"👥 Количество игроков: <b>{len(game.list_player)}</b>\n"
            f"🕵️ Количество шпионов: <b>{game.count_spy if game.status_count_spy == 'normal' else '?'}</b>",
            parse_mode="HTML",
            reply_markup=await kb.start_game()
        )
        await callback.answer()
        
    
@router.callback_query(F.data == "change_mode")
async def mode_selection(callback: CallbackQuery):
    user_id = str(callback.from_user.id)

    if user_id not in active_games:
        active_games[user_id] = Game(id_create=user_id)

    game = active_games[user_id]
    current_mode = game.get_current_mode() 
    await callback.answer()
    await callback.message.edit_text(
        text="⚙️ <b>Выберите режим игры:</b>",
        parse_mode="HTML",
        reply_markup=await kb.get_mode_button(current_mode=current_mode),
    )
    await callback.answer()
    
@router.callback_query(F.data == 'more_mode_info')
async def info_mode(callback: CallbackQuery):
    text = (
        "📖 <b>Справочник по режимам:</b>\n\n"
        "🔹 <b>Обычный режим</b> — классическая игра. Мирные знают слово и тему, шпион не знает ничего.\n\n"
        "🔹 <b>Ложный мирный</b> — хитрость для шпиона! Ему выдается похожее слово из той же темы. Он думает, что он мирный, но слово чуток отличается. Главная задача шпиона — не раскрыться, выжить и запутать остальных.\n"
        "<i>Примечание:</i> Количество необходимых для изгнания игроков зависит от общего числа участников (например, при 5 игроках нужно выбыть ~2 человека, около 40%)."
    )
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=await kb.more_detail_about_mode())
       
@router.callback_query(F.data == "stop_adding")
async def stop_adding(callback: CallbackQuery, state: FSMContext):
    user_id = str(callback.from_user.id)
    data = await fc.get_player_data()
    
    if user_id not in data:
        await callback.answer("❌ Данные не найдены", show_alert=True)
        return
    
    player_list = data[user_id]['player_list']
    
    if len(player_list) < config.MINSIZE_PLAYER:
        await callback.answer(
            f"⚠️ Нельзя начать игру — мало игроков!\n\n"
            f"Текущее количество: {len(player_list)}\n"
            f"Минимум нужно: {config.MINSIZE_PLAYER}",
            show_alert=True
        )
        return  
    
    await state.clear()
    
    game = Game(user_id)
    active_games[user_id] = game
    game.set_player_list(player_list)
    apply_spy_generate(game)
    
    await callback.message.edit_text(
        f"🛑 <b>Набор игроков остановлен.</b>\n\n"
        f"👥 Игроков: <b>{len(game.list_player)}</b>\n"
        f"🕵️ Шпионов: <b>{game.count_spy}</b>",
        parse_mode="HTML",
        reply_markup=await kb.start_game()
    )
    await callback.answer()

@router.callback_query(F.data == "menu_add_player")
async def cmd_add_player(callback: CallbackQuery, state: FSMContext):
    user_id = str(callback.from_user.id)
    data = await fc.get_player_data()
    
    if user_id not in data:
        await callback.answer("❌ Данные не найдены", show_alert=True)
        return
        
    player_list = data[user_id]['player_list']
    
    if len(player_list) >= config.MAXSIZE_PLAYER:
        await callback.answer(
            f"❌ Достигнут максимум игроков ({config.MAXSIZE_PLAYER})!",
            show_alert=True
        )
        return
        
    await state.set_state(GameRegistration.waiting_for_player_name)
    
    await callback.message.edit_text(
        f"➕ <b>Добавление игрока</b>\n\n"
        f"Текущих игроков: <b>{len(player_list)}/{config.MAXSIZE_PLAYER}</b>\n\n"
        f"✍️ Введите имя для <b>{len(player_list) + 1}-го игрока</b>:",
        parse_mode="HTML",
        reply_markup=await kb.stop_adding_keyboard()
    )
    await callback.answer()
    
@router.callback_query(F.data == "menu_delete_player")
async def menu_delete(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    data = await fc.get_player_data()
        
    if user_id not in data:
        await callback.answer("❌ Данные не найдены", show_alert=True)
        return
    player_list = data[user_id]['player_list']
    if not player_list:
        await callback.answer("⚠️ В списке пока нет игроков!", show_alert=True)
        return
    text = "🗑 <b>Выберите игрока, которого хотите удалить:</b>"
    await callback.message.answer(text=text, parse_mode="HTML", reply_markup=await kb.delete_player_button(player_list=player_list))
    await callback.answer()
    
@router.callback_query(lambda c: c.data and c.data.startswith('delete_player_'))
async def delte_player(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    name_player = callback.data.removeprefix('delete_player_')
    
    data = await fc.get_player_data()
    if user_id not in data:
        await callback.answer("❌ Данные не найдены", show_alert=True)
        return
    
    player_list = data[user_id]['player_list']
    
    if name_player in player_list:
        player_list.remove(name_player)
        await fc.dump_player_data(data=data)
        
        if user_id in active_games:
            game = active_games[user_id]
            game.set_player_list(player_list)
            apply_spy_generate(game)
            
        await callback.answer(f"🗑 Игрок {name_player} удален!")
        await callback.message.edit_reply_markup(
            reply_markup=await kb.delete_player_button(player_list=player_list)
        )
    else:
        await callback.answer(f"⚠️ Игрок {name_player} уже удален.", show_alert=True)
        
@router.callback_query(F.data == "back_to_menu_game")
async def back_to_menu_game(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    data = await fc.get_player_data()
    player_list = data.get(user_id, {}).get('player_list', [])
    
    if user_id not in active_games:
        active_games[user_id] = Game(user_id)
        
    game = active_games[user_id]
    game.set_player_list(player_list)
    apply_spy_generate(game)
    
    await callback.message.edit_text(
        f"📋 <b>Настройка лобби:</b>\n\n"
        f"👥 Количество игроков: <b>{len(game.list_player)}</b>\n"
        f"🕵️ Количество шпионов: <b>{game.count_spy if game.status_count_spy == 'normal' else '?'}</b>",
        parse_mode="HTML",
        reply_markup=await kb.start_game()
    )
    await callback.answer()
    
@router.callback_query(lambda c: c.data and c.data.startswith('set_mode_'))
async def set_mode(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    mode = str(callback.data.removeprefix('set_mode_'))
    
    if user_id not in active_games:
        active_games[user_id] = Game(id_create=user_id)
        
    game = active_games[user_id]
    
    if game.get_current_mode() == mode:
        await callback.answer("⚠️ Этот режим уже выбран!")
        return
        
    game.set_mode(mode)
    
    await callback.message.edit_reply_markup(
        reply_markup=await kb.get_mode_button(current_mode=mode)
    )
    await callback.answer("✅ Режим успешно изменен!")
    
@router.callback_query(F.data == "change_count_spy")
async def menu_change_count_spy(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    data = await fc.get_player_data()
    player_list = data.get(user_id, {}).get('player_list', [])
    
    if len(player_list) < config.MINSIZE_PLAYER:
        await callback.answer(
            f"⚠️ Сначала добавьте минимум {config.MINSIZE_PLAYER} игроков!", 
            show_alert=True
        )
        return
    
    if user_id not in active_games:
        active_games[user_id] = Game(id_create=user_id)

    game = active_games[user_id] 
    game.set_player_list(player_list)
    
    max_spy = game.get_max_spy()
    if game.count_spy > max_spy:
        game.set_count_spy(max_spy)
    
    is_game_active = data.get(user_id, {}).get('game_status') == 'on'
    back_cb = "back_to_menu_game" if is_game_active else "menu"
    
    current_display_spy = 0 if game.status_count_spy == "random" else game.count_spy
    await callback.message.edit_text(
        f"🕵️ <b>Настройка шпионов</b>\n\n"
        f"👥 Игроков в лобби: <b>{len(player_list)}</b> (макс. шпионов: {max_spy})\n\n"
        f"Выберите количество шпионов:",
        parse_mode="HTML",
        reply_markup=await kb.get_spy_count_keyboard(
            max_spy=max_spy, 
            current_spy=current_display_spy,
            back_callback=back_cb
        )
    )
    await callback.answer()
    
@router.callback_query(lambda c: c.data and c.data.startswith('set_spy_'))
async def set_spy_count(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    selected_spy = int(callback.data.removeprefix('set_spy_'))
    
    data = await fc.get_player_data()
    player_list = data.get(user_id, {}).get('player_list', [])
    
    if user_id not in active_games:
        active_games[user_id] = Game(id_create=user_id)
        
    game = active_games[user_id]
    game.set_player_list(player_list)
    game.status_count_spy = "normal"
    
    if game.count_spy == selected_spy:
        await callback.answer("⚠️ Такое количество шпионов уже выбрано!")
        return
        
    game.set_count_spy(selected_spy)
    max_spy = game.get_max_spy()
    
    is_game_active = data.get(user_id, {}).get('game_status') == 'on'
    back_cb = "back_to_menu_game" if is_game_active else "menu"
    
    await callback.message.edit_reply_markup(
        reply_markup=await kb.get_spy_count_keyboard(
            max_spy=max_spy, 
            current_spy=selected_spy,
            back_callback=back_cb
        )
    )
    await callback.answer(f"✅ Выбрано шпионов: {selected_spy}")
    
@router.callback_query(F.data == "set_random_count_spy")
async def random_count_spy(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    data = await fc.get_player_data()
    
    if user_id not in active_games:
        active_games[user_id] = Game(id_create=user_id)
    game = active_games[user_id]
    game.status_count_spy = "random"
    
    game.generate_random_count_spy()
    max_spy = game.get_max_spy()
    is_game_active = data.get(user_id, {}).get('game_status') == 'on'
    back_cb = "back_to_menu_game" if is_game_active else "menu"
    
    await callback.message.edit_reply_markup(
        reply_markup=await kb.get_spy_count_keyboard(
            max_spy=max_spy,
            current_spy=0,
            back_callback=back_cb
        )
    )
    await callback.answer("🎲 Включен случайный выбор шпионов!")
    
@router.callback_query(F.data == "start_game")
async def init_game(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    data = await fc.get_player_data()
    player_list = data.get(user_id, {}).get('player_list', [])
     
    if user_id not in active_games:
        active_games[user_id] = Game(id_create=user_id)
    game = active_games[user_id]
    
    if not game.list_player and player_list:
        game.set_player_list(player_list)
        apply_spy_generate(game)
    
    if not game.list_player:
        await callback.answer("⚠️ Сначала добавьте игроков в базу!", show_alert=True)
        return

    if len(game.list_player) < config.MINSIZE_PLAYER:
        await callback.answer(
            f"⚠️ Для игры нужно минимум {config.MINSIZE_PLAYER} игроков! Сейчас: {len(game.list_player)}", 
            show_alert=True
        )
        return
    
    await game.generate_role() 
    await callback.answer()
    
    await callback.message.answer(
        f"🚀 <b>Игра начинается!</b>\n\n"
        f"📱 Передайте телефон первому игроку:\n👉 <b>{game.list_player[0]}</b>",
        parse_mode="HTML",
        reply_markup=kb.button_start
    )
    
@router.callback_query(F.data == "next")
async def next_player(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    if user_id not in active_games:
        await callback.answer("⚠️ Игра не найдена. Начните заново.", show_alert=True)
        return
    game = active_games[user_id]
    index = game.current_index
    
    if index >= len(game.list_player):
        await callback.message.edit_text(
            "🏁 <b>Игра завершена!</b>\nВсе игроки ознакомились со своими ролями.",
            parse_mode="HTML",
            reply_markup=kb.endgame
        )
        await callback.answer()
        return
    
    name = game.list_player[index]      
    theme = game.theme     
    role = game.dict_player[name]["role"]
    word = game.dict_player[name]["word"]
    
    if game.status_game == "before_show":
        game.status_game = "show"
        
        if role == "spy":
            if game.mode == "false":
                text_msg = f"👤 <b>{name}</b>, вы мирный.\n\n📂 Тема: <b>{theme}</b>\n🔑 Слово: <b>{word}</b>"
            elif game.mode == "normal":
                text_msg = f"🕵️‍♂️ <b>{name}</b>, вы <b>ШПИОН</b>!\n\n📂 Тема: <b>{theme}</b>" 
        else:
            text_msg = f"👤 <b>{name}</b>, вы мирный.\n\n📂 Тема: <b>{theme}</b>\n🔑 Слово: <b>{word}</b>"
            
        await callback.message.edit_text(
            text=text_msg, 
            parse_mode="HTML",
            reply_markup=await kb.next_button(index=index)
        )
        await callback.answer()
            
    elif game.status_game == "show":
        game.status_game = "before_show"
        game.set_index(index + 1)
        
        if game.current_index < len(game.list_player):
            next_name = game.list_player[game.current_index]
            await callback.message.edit_text(
                text=f"🔄 Передайте телефон следующему игроку:\n👉 <b>{next_name}</b>",
                parse_mode="HTML",
                reply_markup=kb.button_start
            )
        else:
            await callback.message.edit_text(
                text="✅ <b>Все игроки посмотрели свои роли!</b>\n\n🗣 Начинайте обсуждение и поиск шпиона!",
                parse_mode="HTML", 
                reply_markup=kb.endgame
            )

    await callback.answer()
        
@router.callback_query(F.data == "back")
async def to_back(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    if user_id not in active_games:
        await callback.answer(text="⚠️ У вас нет активных игр, вы будете перенесены в меню", show_alert=True)
        await show_menu(callback)
        return
    
    game = active_games[user_id]
    new_index = max(0, game.current_index - 1)
    game.set_index(new_index)
    index = game.current_index
    
    name = game.list_player[index]      
    game.status_game = "before_show"
    
    await callback.message.edit_text(
        text=f"🔄 Передайте телефон игроку:\n👉 <b>{name}</b>",
        parse_mode="HTML",
        reply_markup=kb.button_start
    )
    await callback.answer()
         
    
@router.callback_query(F.data == "game_over")
async def game_over(callback: CallbackQuery):
    user_id = str(callback.from_user.id)
    
    if user_id not in active_games:
        await callback.answer(text="⚠️ У вас нет активных игр, вы будете перенесены в меню", show_alert=True)
        await show_menu(callback)
        return
        
    game = active_games[user_id]
    player_list = game.list_player
    
    text = f"📊 <b>Итоги игры</b>\n\n🔑 Загаданное слово: <b>{game.secret_word}</b>\n\n"
    for player in player_list:
        if game.dict_player[player]["role"] == "spy":
            if game.mode == "false":
                text += f"🕵️‍♂️ <b>{player}</b> — шпион (его слово: <i>{game.dict_player[player]['word']}</i>)\n"
            elif game.mode == "normal":
                text += f"🕵️‍♂️ <b>{player}</b> — шпион!\n"
        elif game.dict_player[player]["role"] == "nospy":
            text += f"👤 {player} — мирный\n"
            
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=kb.back_to_menu)
    await callback.answer()

@router.callback_query(F.data)
async def callback_glushilka(callback: CallbackQuery):
    await callback.answer(f'🚧 Раздел «{callback.data}» находится в разработке!', show_alert=True)