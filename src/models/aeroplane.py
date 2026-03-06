"""Модуль с классом Aeroplane для представления данных о самолете."""

import re
from typing import Optional, Union


class Aeroplane:
    """
    Класс для представления самолета с данными из OpenSky API.

    Поддерживает сравнение по высоте и скорости, валидацию данных.
    """

    __slots__ = ("_icao24", "_callsign", "_country", "_latitude", "_longitude", "_altitude", "_velocity", "_on_ground")

    def __init__(
        self,
        icao24: str,
        callsign: str,
        country: str,
        altitude: Union[int, float],
        velocity: Union[int, float],
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        on_ground: bool = False,
    ) -> None:
        """
        Инициализировать объект Aeroplane.

        :param icao24: Уникальный идентификатор ICAO24
        :param callsign: Позывной рейса
        :param country: Страна регистрации
        :param altitude: Высота полета в метрах
        :param velocity: Горизонтальная скорость в м/с
        :param latitude: Широта позиции (опционально)
        :param longitude: Долгота позиции (опционально)
        :param on_ground: Находится ли на земле
        """
        self._icao24 = self._validate_icao24(icao24)
        self._callsign = self._validate_callsign(callsign)
        self._country = self._validate_country(country)
        self._altitude = self._validate_altitude(altitude)
        self._velocity = self._validate_velocity(velocity)
        self._latitude = self._validate_coordinate(latitude) if latitude else None
        self._longitude = self._validate_coordinate(longitude) if longitude else None
        self._on_ground = bool(on_ground)

    # === Валидаторы (приватные) ===

    @staticmethod
    def _validate_icao24(value: str) -> str:
        """Валидировать ICAO24 код (6 шестнадцатеричных символов)."""
        if not re.match(r"^[0-9a-fA-F]{6}$", value.strip()):
            raise ValueError(f"Invalid ICAO24 format: {value}")
        return value.strip().lower()

    @staticmethod
    def _validate_callsign(value: str) -> str:
        """Валидировать позывной (не пустой, до 7 символов)."""
        cleaned = value.strip().upper()
        if not cleaned or len(cleaned) > 7:
            raise ValueError(f"Invalid callsign: {value}")
        return cleaned

    @staticmethod
    def _validate_country(value: str) -> str:
        """Валидировать название страны."""
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Country name cannot be empty")
        return cleaned

    @staticmethod
    def _validate_altitude(value: Union[int, float]) -> float:
        """Валидировать высоту (не отрицательная)."""
        altitude = float(value)
        if altitude < 0:
            raise ValueError(f"Altitude cannot be negative: {altitude}")
        return altitude

    @staticmethod
    def _validate_velocity(value: Union[int, float]) -> float:
        """Валидировать скорость (не отрицательная)."""
        velocity = float(value)
        if velocity < 0:
            raise ValueError(f"Velocity cannot be negative: {velocity}")
        return velocity

    @staticmethod
    def _validate_coordinate(value: Optional[float]) -> float:
        """Валидировать географическую координату."""
        if value is None:
            return 0.0
        val = float(value)
        if not (-90 <= val <= 90):
            raise ValueError(f"Invalid coordinate value: {val}")
        return val

    # === Геттеры ===

    @property
    def callsign(self) -> str:
        return self._callsign

    @property
    def country(self) -> str:
        return self._country

    @property
    def altitude(self) -> float:
        return self._altitude

    @property
    def velocity(self) -> float:
        return self._velocity

    @property
    def on_ground(self) -> bool:
        return self._on_ground

    @property
    def icao24(self) -> str:
        """Вернуть ICAO24 код самолета."""
        return self._icao24

    # === Методы сравнения (магические) ===

    def __eq__(self, other: object) -> bool:
        """Сравнение по ICAO24."""
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self._icao24 == other._icao24

    def __lt__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте для сортировки."""
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self._altitude < other._altitude

    def __gt__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте (обратное)."""
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self._altitude > other._altitude

    def __le__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте (меньше или равно)."""
        return self == other or self < other

    def __ge__(self, other: "Aeroplane") -> bool:
        """Сравнение по высоте (больше или равно)."""
        return self == other or self > other

    # === Методы сравнения по скорости ===

    def is_faster_than(self, other: "Aeroplane") -> bool:
        """Проверить, летит ли этот самолет быстрее другого."""
        return self._velocity > other._velocity

    def is_higher_than(self, other: "Aeroplane") -> bool:
        """Проверить, летит ли этот самолет выше другого."""
        return self._altitude > other._altitude

    # === Представление ===

    def __repr__(self) -> str:
        return (
            f"Aeroplane(icao24='{self._icao24}', callsign='{self._callsign}', "
            f"country='{self._country}', altitude={self._altitude}m, "
            f"velocity={self._velocity}m/s)"
        )

    def __str__(self) -> str:
        status = "на земле" if self._on_ground else "в полете"
        return (
            f"✈ {self._callsign} ({self._country}) | "
            f"{status} | H: {self._altitude:.0f}м | V: {self._velocity:.1f}м/с"
        )

    # === Статический метод для преобразования сырых данных ===

    @staticmethod
    def from_opensky_state(state: list) -> Optional["Aeroplane"]:
        """
        Создать объект Aeroplane из списка состояния OpenSky.

        :param state: Список из 17 элементов от OpenSky API
        :return: Объект Aeroplane или None при ошибке
        """
        try:
            if len(state) < 11:
                return None

            icao24 = str(state[0]).strip()
            callsign = str(state[1]).strip() or f"UNKNOWN_{icao24[:4]}"
            country = str(state[2]).strip() if state[2] else "Unknown"
            altitude = float(state[7]) if state[7] is not None else 0
            velocity = float(state[9]) if state[9] is not None else 0
            latitude = float(state[6]) if state[6] is not None else None
            longitude = float(state[5]) if state[5] is not None else None
            on_ground = bool(state[8])

            return Aeroplane(
                icao24=icao24,
                callsign=callsign,
                country=country,
                altitude=altitude,
                velocity=velocity,
                latitude=latitude,
                longitude=longitude,
                on_ground=on_ground,
            )
        except (ValueError, IndexError, TypeError):
            return None
