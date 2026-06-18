# Nero & Dori Bots

Два CLI AI-чат бота на Python с общей кодовой базой. Оба используют
OpenAI API через [ProxyAPI](https://proxyapi.ru).

## Боты

| Бот | Память | Описание |
|-----|--------|----------|
| **Nero** | да | Хранит до 20 последних сообщений в SQLite. Контекст сохраняется между перезапусками. |
| **Dori** | нет | Каждый запрос отправляется в модель отдельно, без истории диалога. |

### Команды в чате

- `exit` или `Ctrl-C` — выход из бота
- `/clear` — очистка контекста (только Nero, удаляет данные из БД)

## Требования

- Python 3.11+
- Ключ API ProxyAPI

## Установка

```bash
# Создать виртуальное окружение
make venv

# Установить зависимости
.venv/bin/pip install -r requirements.txt
```

Скопируйте шаблон переменных окружения и укажите ключ:

```bash
cp .env.example .env
```

Параметры в `.env`:

| Переменная | Описание |
|------------|----------|
| `PRXYAPI_API_KEY` | Ключ ProxyAPI (обязательно) |
| `OPENAI_MODEL` | Модель OpenAI (по умолчанию `gpt-4o-mini`) |

## Запуск

Через Makefile:

```bash
make neo    # бот Nero (с памятью)
make dori   # бот Dori (без памяти)
```

Через Python:

```bash
.venv/bin/python -m bots -b nero
.venv/bin/python -m bots -b dori
```

Универсальный запуск с аргументами:

```bash
make run ARGS="-b nero"
```

## Пример диалога

```
Nero bot started.
Type 'exit' or press Ctrl-C to quit.
Type '/clear' to clear saved context.
🧑 Привет!
🤖 Здравствуйте! Чем могу помочь?
```

## Структура проекта

```
bots/
  cli.py           # точка входа, аргумент -b
  chat.py          # интерактивный цикл чата
  client.py        # единый клиент ProxyAPI
  config.py        # настройки из .env
  memory/
    base.py        # интерфейс хранилища сообщений
    sqlite.py      # память Nero (SQLite)
    null.py        # отсутствие памяти (Dori)
data/              # SQLite-база Nero (создаётся автоматически)
```

## Зависимости

- [openai](https://github.com/openai/openai-python) — SDK OpenAI
- [python-dotenv](https://github.com/theskumar/python-dotenv) — загрузка
  `.env`
