# 🏦 Bank Churn Prediction API

FastAPI-сервис для анализа текста и **предсказания оттока клиентов банка** с помощью CatBoost модели.

## 📋 Возможности

| Эндпоинт | Метод | Описание |
|----------|-------|----------|
| `/predict` | POST | Предсказание оттока клиента |
| `/stats` | POST | Статистика по словам в тексте |
| `/analyze` | POST | Проверка на палиндром и анаграмму |
| `/health` | GET | Проверка работоспособности сервиса |

## 🚀 Быстрый старт

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Запуск сервера

```bash
uvicorn backend.app:app --reload
```

Сервер запустится на `http://localhost:8000`

📖 **Swagger-документация** доступна по адресу: `http://localhost:8000/docs`

## 🤖 Предсказание оттока

### Запрос

```json
{
  "credit_score": 650,
  "country": "Germany",
  "gender": "Female",
  "age": 42,
  "tenure": 6,
  "balance": 120000.50,
  "products_number": 2,
  "credit_card": 1,
  "active_member": 1,
  "estimated_salary": 75000.00
}
```

### Ответ

```json
{
  "predict": 0,
  "predict_proba": 0.15
}
```

- **predict**: `0` — клиент лоялен, `1` — вероятный отток
- **predict_proba**: вероятность оттока (от 0 до 1)

### Признаки модели

| Признак | Тип | Описание |
|---------|-----|----------|
| `credit_score` | int | Кредитный рейтинг (100–1000) |
| `country` | str | Страна проживания |
| `gender` | str | Пол (`Male` / `Female`) |
| `age` | int | Возраст (18–100) |
| `tenure` | int | Месяцев обслуживания (0–24) |
| `balance` | float | Баланс счёта |
| `products_number` | int | Количество продуктов (0–5) |
| `credit_card` | int | Наличие кредитной карты (0/1) |
| `active_member` | int | Статус активного клиента (0/1) |
| `estimated_salary` | float | Предполагаемая зарплата |

## 📊 Обучение модели

Модель — **CatBoostClassifier** с параметрами:
- 800 итераций, learning_rate=0.05, depth=5
- Ранняя остановка через `F1` метрику
- Автобалансировка классов (`SqrtBalanced`)

Для обучения запусти:

```bash
python pandas/model.py
```

> ⚠️ Требуется подключение к PostgreSQL (переменная `DATABASE_URL` в `.env`)

## 🛠 Структура проекта

```
├── backend/            # FastAPI приложение
│   ├── app.py          # Основные эндпоинты
│   └── schemas.py      # Pydantic схемы запросов/ответов
├── algorithms/         # Алгоритмы анализа текста
│   ├── count_words.py  # Подсчёт слов
│   ├── is_palindrome.py # Проверка палиндрома
│   └── is_anagram.py   # Проверка анаграммы
├── pandas/             # Обучение модели
│   ├── model.py        # Скрипт обучения CatBoost
│   └── train_model.ipynb # Jupyter ноутбук
├── datasets/           # Датасеты для обучения
├── requirements.txt    # Python зависимости
└── create_table.sql    # SQL схема таблицы bank_churn
```

## 🗄 База данных

Для загрузки данных нужна таблица `bank_churn`. Схема — в файле [`create_table.sql`](create_table.sql).

Переменная `DATABASE_URL` указывается в `.env`:

```
DATABASE_URL=postgresql://user:password@localhost:5432/bank_db
```

## 📦 Зависимости

- **FastAPI** + **uvicorn** — веб-сервер
- **CatBoost** — ML модель
- **pandas** + **scikit-learn** — обработка данных
- **SQLAlchemy** — подключение к БД
- **pydantic** — валидация схем

## 📝 Лицензия

MIT
