# 🛫 Aircraft Tracker

Интеграция с API OpenSky Network и Nominatim для отслеживания самолётов в воздушном пространстве выбранных стран.

## 📋 Описание

Проект представляет собой консольное приложение на Python, которое позволяет:
- Получать данные о самолётах в реальном времени через API OpenSky Network
- Определять географические границы стран через API Nominatim (OpenStreetMap)
- Фильтровать и сортировать данные о самолётах
- Сохранять информацию в JSON-файл для последующего анализа

## ✨ Особенности

- **Работа с внешними API** — интеграция с OpenSky Network и Nominatim
- **Объектно-ориентированный дизайн** — абстрактные классы, наследование, инкапсуляция
- **Валидация данных** — проверка корректности данных при инициализации объектов
- **Сравнение самолётов** — магические методы для сравнения по высоте и скорости
- **Гибкое хранилище** — абстракция для работы с файлами (JSON, CSV, TXT)
- **Покрытие тестами** — более 85% кода покрыто юнит-тестами
- **Типизация** — полная аннотация типов с проверкой через MyPy
- **Код-стиль** — соответствие PEP 8, форматирование через Black и isort

## 📁 Структура проекта
```
aircraft_tracker/
├── .gitignore # Игнорируемые файлы Git
├── pyproject.toml # Конфигурация Poetry и зависимости
├── README.md # Этот файл
├── main.py # Точка входа в приложение
├── src/
│ ├── init.py
│ ├── api/
│ │ ├── init.py
│ │ ├── abstract.py # Абстрактный класс APIAdapter
│ │ └── opensky_adapter.py # Реализация для OpenSky + Nominatim
│ ├── models/
│ │ ├── init.py
│ │ └── aeroplane.py # Класс Aeroplane
│ ├── storage/
│ │ ├── init.py
│ │ ├── abstract.py # Абстрактный класс FileStorage
│ │ └── json_storage.py # Реализация JSON-хранилища
│ └── utils/
│ ├── init.py
│ └── helpers.py # Вспомогательные функции
├── tests/
│ ├── init.py
│ ├── test_aeroplane.py # Тесты класса Aeroplane
│ ├── test_api.py # Тесты API-адаптера
│ ├── test_helpers.py # Тесты вспомогательных функций
│ └── test_storage.py # Тесты хранилища
└── data/
└── aeroplanes.json # Файл для сохранения данных
```

## 🚀 Установка

### Требования

- Python 3.10 или выше
- Poetry (менеджер зависимостей)

### Шаг 1: Установка Poetry
**Windows (PowerShell):**
```bash
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python 
```
**macOS/Linux:**
```bash
curl -sSL https://install.python-poetry.org | python3 -
```
### Шаг 2: Клонирование репозитория
```bash
git clone <URL-репозитория>
cd aircraft_tracker
```
### Шаг 3: Установка зависимостей
```bash
poetry install
```
### Шаг 4: Активация виртуального окружения
```bash
poetry install
```

### ▶️ Запуск
```bash
poetry run python main.py
```
### Запуск тестов
```bash
# Все тесты с отчётом о покрытии
poetry run pytest --cov=src --cov-report=term-missing

# HTML-отчёт о покрытии
poetry run pytest --cov=src --cov-report=html
# Отчёт откроется в: htmlcov/index.html
```
### Проверка качества кода
```bash
# Форматирование кода
poetry run isort .
poetry run black .

# Проверка стиля (PEP 8)
poetry run flake8

# Проверка типов
poetry run mypy src
```

### 🎮 Использование
После запуска приложения доступно меню:
```
📋 Меню:
1. 🔍 Найти самолеты по стране
2. 📊 Топ-N самолетов по высоте
3. 🌍 Фильтр по стране регистрации
4. 📁 Показать все сохраненные самолеты
5. 🚪 Выход
```

### 📦 Зависимости
Основные
```
Пакет          Версия        Описание
pandas         ^3.0.1        Работа с табличными данными
openpyxl       ^3.1.5        Работа с Excel-файлами
requests       ^2.32.3       HTTP-запросы к API
python-dotenv  ^1.0.1        Управление переменными окружения
pytest         ^8.3.4        Фреймворк для тестирования
pytest-cov     ^6.0.0        Покрытие кода тестами
flake8         ^7.1.1        Проверка стиля кода
black          ^24.10.0      Форматирование кода
isort          ^5.13.2       Сортировка импортов
mypy           ^1.14.1       Проверка типов
```

### 📝 Лицензия
Проект создан в учебных целях.

### 👤 Автор
Aleksandrina Anna  
Email: kurai@vk.com

### 📚 API Документация
OpenSky Network API  
Nominatim API

### ⚠️ Примечания
= API Nominatim требует указания User-Agent в заголовках запросов  
= API OpenSky имеет ограничения на частоту запросов (рекомендуется задержка 1-2 секунды)  
= Географические границы стран приблизительные (прямоугольник по bounding box)  
= Данные о самолётах обновляются в реальном времени и могут отличаться при повторных запросах  

