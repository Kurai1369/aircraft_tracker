"""Модуль с вспомогательными функциями для проекта."""

from typing import Callable, List, TypeVar

from src.models.aeroplane import Aeroplane

T = TypeVar("T")


def filter_by_country(aeroplanes: List[Aeroplane], countries: List[str]) -> List[Aeroplane]:
    """
    Отфильтровать самолеты по списку стран регистрации.

    :param aeroplanes: Список самолетов
    :param countries: Список названий стран
    :return: Отфильтрованный список
    """
    countries_lower = [c.lower().strip() for c in countries]
    return [a for a in aeroplanes if a.country.lower() in countries_lower]


def filter_by_altitude_range(aeroplanes: List[Aeroplane], min_alt: float, max_alt: float) -> List[Aeroplane]:
    """
    Отфильтровать самолеты по диапазону высот.

    :param aeroplanes: Список самолетов
    :param min_alt: Минимальная высота
    :param max_alt: Максимальная высота
    :return: Отфильтрованный список
    """
    return [a for a in aeroplanes if min_alt <= a.altitude <= max_alt]


def sort_by_altitude(aeroplanes: List[Aeroplane], reverse: bool = True) -> List[Aeroplane]:
    """
    Отсортировать самолеты по высоте.

    :param aeroplanes: Список самолетов
    :param reverse: По убыванию (True) или возрастанию (False)
    :return: Отсортированный список
    """
    return sorted(aeroplanes, key=lambda x: x.altitude, reverse=reverse)


def get_top_n(aeroplanes: List[Aeroplane], n: int, key: Callable[[Aeroplane], float]) -> List[Aeroplane]:
    """
    Получить топ-N элементов по заданному ключу.

    :param aeroplanes: Список самолетов
    :param n: Количество элементов
    :param key: Функция для извлечения значения сравнения
    :return: Список топ-N самолетов
    """
    return sorted(aeroplanes, key=key, reverse=True)[:n]


def format_aeroplane_output(aeroplane: Aeroplane) -> str:
    """
    Форматировать вывод информации о самолете для пользователя.

    :param aeroplane: Объект Aeroplane
    :return: Человекочитаемая строка
    """
    status = "🟢 На земле" if aeroplane.on_ground else "✈️ В полете"
    return (
        f"▸ {aeroplane.callsign:<8} | {aeroplane.country:<15} | "
        f"{status} | H: {aeroplane.altitude:>6.0f}м | V: {aeroplane.velocity:>5.1f}м/с"
    )
