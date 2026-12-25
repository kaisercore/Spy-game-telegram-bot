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
