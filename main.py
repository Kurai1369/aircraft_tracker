"""Точка входа в приложение Aircraft Tracker."""

import json
import sys
import time
from typing import List, Optional

import requests

from src.api.opensky_adapter import OpenSkyAdapter
from src.models.aeroplane import Aeroplane
from src.storage.json_storage import JSONStorage
from src.utils.helpers import filter_by_country, format_aeroplane_output, get_top_n, sort_by_altitude


def parse_altitude_range(input_str: str) -> Optional[tuple[float, float]]:
    """
    Разобрать строку диапазона высот в кортеж (min, max).

    :param input_str: Строка вида "10000 - 15000"
    :return: Кортеж (min, max) или None при ошибке
    """
    try:
        parts = input_str.replace("-", " ").split()
        if len(parts) != 2:
            return None
        min_alt, max_alt = float(parts[0]), float(parts[1])
        return (min_alt, max_alt) if min_alt <= max_alt else None
    except (ValueError, IndexError):
        return None


def user_interaction() -> None:
    """Основная функция взаимодействия с пользователем через консоль."""
    print("\n🛫 Aircraft Tracker — Добро пожаловать! 🛫\n")

    api = OpenSkyAdapter()
    storage = JSONStorage()

    while True:
        print("\n📋 Меню:")
        print("1. 🔍 Найти самолеты по стране")
        print("2. 📊 Топ-N самолетов по высоте")
        print("3. 🌍 Фильтр по стране регистрации")
        print("4. 📁 Показать все сохраненные самолеты")
        print("5. 🚪 Выход")

        choice = input("\nВыберите действие (1-5): ").strip()

        if choice == "1":
            country = input("Введите название страны (на английском): ").strip()
            if not country:
                print("❌ Страна не указана")
                continue

            try:
                time.sleep(1)
                print(f"⏳ Запрос данных для '{country}'...")
                raw_data = api.get_data(country)
                states = raw_data.get("states", [])

                if not states:
                    print("ℹ️ Самолеты не найдены в указанном регионе")
                    continue

                aeroplanes: List[Aeroplane] = []
                for state in states:
                    plane = Aeroplane.from_opensky_state(state)
                    if plane:
                        aeroplanes.append(plane)
                        storage.add(plane)

                print(f"\n✅ Найдено {len(aeroplanes)} самолет(ов)\n")
                for plane in sort_by_altitude(aeroplanes)[:10]:
                    print(format_aeroplane_output(plane))

            except ValueError as e:
                # ✅ Ошибка API (например, страна не найдена)
                print(f"❌ Ошибка API: {e}")
            except json.JSONDecodeError as e:
                # ✅ Ошибка парсинга JSON
                print(f"❌ Ошибка формата данных: {e}")
            except requests.RequestException as e:
                # ✅ Ошибка сети
                print(f"❌ Ошибка соединения: {e}")
            except Exception as e:
                # ✅ Любая другая ошибка
                print(f"❌ Неожиданная ошибка: {type(e).__name__}: {e}")

        elif choice == "2":
            n_input = input("Введите количество самолетов для топа (N): ").strip()
            if not n_input.isdigit() or int(n_input) <= 0:
                print("❌ Введите положительное число")
                continue
            n = int(n_input)

            all_planes = storage.get_all()
            if not all_planes:
                print("ℹ️ Нет сохраненных данных. Сначала выполните поиск по стране.")
                continue

            top = get_top_n(all_planes, n, key=lambda x: x.altitude)
            print(f"\n🏆 Топ-{n} по высоте:\n")
            for i, plane in enumerate(top, 1):
                print(f"{i}. {format_aeroplane_output(plane)}")

        elif choice == "3":
            countries_input = input("Введите страны через запятую: ").strip()
            if not countries_input:
                print("❌ Не указаны страны")
                continue
            countries = [c.strip() for c in countries_input.split(",")]

            filtered = filter_by_country(storage.get_all(), countries)
            if not filtered:
                print("ℹ️ Самолеты не найдены по указанным странам")
                continue

            print(f"\n✅ Найдено {len(filtered)} самолет(ов):\n")
            for plane in sort_by_altitude(filtered):
                print(format_aeroplane_output(plane))

        elif choice == "4":
            all_planes = storage.get_all()
            if not all_planes:
                print("ℹ️ Хранилище пусто")
                continue
            print(f"\n📦 Все сохраненные самолеты ({len(all_planes)}):\n")
            for plane in sort_by_altitude(all_planes):
                print(format_aeroplane_output(plane))

        elif choice == "5":
            print("\n👋 До свидания! Хороших полетов! ✈️")
            break

        else:
            print("❌ Неверный выбор, попробуйте снова")


if __name__ == "__main__":
    try:
        user_interaction()
    except KeyboardInterrupt:
        print("\n\n⚠️ Программа прервана пользователем")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
        sys.exit(1)
