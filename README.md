README.md (English)
Markdown
# Spy Game Telegram Bot

[Русская версия](README.ru.md)

A free, self-hosted Telegram bot for playing the **Spy** social deduction party game with friends — no ads, no forced channel subscriptions, and full control over custom word packs.

## Features

* **Custom topics & words:** easily add your own themes and words via `words.json`.
* **Admin monitoring:** inspect active games (check who is the Spy, who is a civilian, and see the current topic and word) using `/show_game_spy_status`.
* **Easy self-hosting:** all dependencies are listed in `requirements.txt`, and secrets are stored securely in `.env`.

## Customizing Words (`words.json`)

To add your own topics and words, edit the `words.json` file in the root directory using this JSON format:

```json
{
  "Topic Name": [
    "word1",
    "word2",
    "word3"
  ]
}
Quick Start
Clone the repository:

Bash
git clone [https://github.com/](https://github.com/)<your-username>/Spy-game-telegram-bot.git
cd Spy-game-telegram-bot
Create and activate a virtual environment, then install dependencies:

Bash
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

pip install -r requirements.txt
Configure environment variables:
Copy .env.example to .env and fill in your values:

BOT_TOKEN — your bot token from @BotFather.

ADMIN_ID — your numeric Telegram user ID (ID, not username).

Run the bot:

Bash
python tgbot.py
Admin Commands
/show_game_spy_status — lets the admin inspect an active game (Spy, civilians, topic, and secret word). Send the command and enter the Telegram ID of the player whose game you want to check.

Roadmap / Planned Features
Expanded admin panel and support for multiple admins (both in code and directly inside the bot).

Kicking players during a game and automatically checking win conditions afterward.

Adding new topics and words directly through the bot without editing words.json manually.

Status: Active development is currently paused, so updates aren't planned in the near future — feel free to fork and customize it for your own group.


---

### `README.ru.md` (поправленный русский)

```markdown
# Telegram-бот для игры в «Шпиона»

[English version](README.md)

Бесплатный Telegram-бот для игры в **«Шпиона»** в компании друзей — без рекламы, подписок на каналы и с возможностью полностью настраивать свои темы и слова.

## Возможности

* **Свои темы и слова:** можно добавлять любые наборы слов через файл `words.json`.
* **Режим администратора:** просмотр текущих игр (кто шпион, кто мирный, какая тема и слово) через команду `/show_game_spy_status`.
* **Простой запуск:** все зависимости указаны в `requirements.txt`, а секреты вынесены в `.env`.

## Как добавить свои слова (`words.json`)

Открой файл `words.json` в корне проекта и добавь нужные темы и слова в формате JSON:

```json
{
  "Название темы": [
    "слово1",
    "слово2",
    "слово3"
  ]
}
Быстрый старт
Клонируй репозиторий:

Bash
git clone [https://github.com/](https://github.com/)<your-username>/Spy-game-telegram-bot.git
cd Spy-game-telegram-bot
Создай и активируй виртуальное окружение, установи зависимости:

Bash
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

pip install -r requirements.txt
Настрой .env:
Скопируй .env.example в .env и заполни своими данными:

BOT_TOKEN — токен, который выдаёт @BotFather.

ADMIN_ID — твой числовой Telegram ID (именно ID, а не юзернейм).

Запусти бота:

Bash
python tgbot.py
Команды администратора
/show_game_spy_status — позволяет посмотреть текущую игру: кто шпион, кто мирный, а также загаданные тему и слово. Введи команду и укажи ID игрока, чью игру нужно проверить.

Планы на будущее
Расширение возможностей администратора и добавление нескольких админов (как через код, так и напрямую в боте).

Возможность кикать игроков во время партии с автоматической проверкой победы после исключения.

Добавление слов и тем прямо через бота, когда нет доступа к файлу words.json.

Статус: в ближайшее время обновления не планируются — репозиторий можно свободно форкать и дорабатывать под свою компанию.
