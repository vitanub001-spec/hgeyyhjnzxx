# Telegram bot: отвечает "поавле" на всё

## Запуск в Replit

- Создай бота у `@BotFather` и возьми токен
- В Replit добавь `BOT_TOKEN` в Secrets / Environment variables
- Нажми Run (запускается `python main.py`)

## Локальный запуск (Windows / PowerShell)

1) Установи зависимости:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2) Задай переменную окружения (или создай `.env`):

```env
BOT_TOKEN=твой_токен_от_BotFather
```

3) Запусти:

```bash
setx BOT_TOKEN "твой_токен_от_BotFather"
python main.py
```

После этого бот будет отвечать **поавле** на любые сообщения.
