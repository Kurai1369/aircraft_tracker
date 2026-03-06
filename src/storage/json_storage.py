"""Модуль с реализацией JSON-хранилища для самолетов."""

import json
import os
from pathlib import Path
from typing import Any, Dict, List, cast

from src.models.aeroplane import Aeroplane
from src.storage.abstract import FileStorageABC


class JSONStorage(FileStorageABC):
    """Хранилище данных о самолетах в формате JSON."""

    __slots__ = ("_filename", "_data_dir")

    def __init__(self, filename: str = "aeroplanes.json", data_dir: str = "data") -> None:
        """
        Инициализировать JSON-хранилище.

        :param filename: Имя файла для хранения
        :param data_dir: Директория для хранения файлов
        """
        self._data_dir = Path(data_dir)
        self._data_dir.mkdir(parents=True, exist_ok=True)
        self._filename = str(self._data_dir / filename)

    def _load_data(self) -> List[Dict[str, Any]]:
        """
        Загрузить данные из файла.

        :return: Список словарей с данными самолетов
        """
        if not os.path.exists(self._filename):
            return []

        try:
            with open(self._filename, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:  # Проверка на пустой файл
                    return []
                return cast(List[Dict[str, Any]], json.loads(content))
        except json.JSONDecodeError:
            # Если файл повреждён — возвращаем пустой список
            return []

    def _save_data(self, data: List[Dict[str, Any]]) -> None:
        """Сохранить данные в файл."""
        with open(self._filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def _aeroplane_to_dict(self, aeroplane: Aeroplane) -> Dict[str, Any]:
        """Преобразовать объект Aeroplane в словарь."""
        return {
            "icao24": aeroplane._icao24,
            "callsign": aeroplane._callsign,
            "country": aeroplane._country,
            "altitude": aeroplane._altitude,
            "velocity": aeroplane._velocity,
            "latitude": aeroplane._latitude,
            "longitude": aeroplane._longitude,
            "on_ground": aeroplane._on_ground,
        }

    def _dict_to_aeroplane(self, data: Dict[str, Any]) -> Aeroplane:
        """Преобразовать словарь в объект Aeroplane."""
        return Aeroplane(
            icao24=str(data.get("icao24", "")),
            callsign=str(data.get("callsign", "")),
            country=str(data.get("country", "Unknown")),
            altitude=float(data.get("altitude", 0)),
            velocity=float(data.get("velocity", 0)),
            latitude=data.get("latitude") if data.get("latitude") is not None else None,
            longitude=data.get("longitude") if data.get("longitude") is not None else None,
            on_ground=bool(data.get("on_ground", False)),
        )

    def _exists(self, icao24: str) -> bool:
        """Проверить, существует ли самолет с таким ICAO24."""
        data = self._load_data()
        return any(item["icao24"] == icao24 for item in data)

    def add(self, item: Aeroplane) -> bool:
        """Добавить самолет, если его еще нет."""
        if self._exists(item._icao24):
            return False
        data = self._load_data()
        data.append(self._aeroplane_to_dict(item))
        self._save_data(data)
        return True

    def get_all(self) -> List[Aeroplane]:
        """Получить все самолеты."""
        data = self._load_data()
        return [self._dict_to_aeroplane(item) for item in data]

    def get_by_criteria(self, **criteria: Any) -> List[Aeroplane]:
        """Фильтрация по критериям."""
        all_planes = self.get_all()
        result = []
        for plane in all_planes:
            match = True
            for key, value in criteria.items():
                attr = f"_{key}" if hasattr(plane, f"_{key}") else key
                if hasattr(plane, attr):
                    if getattr(plane, attr) != value:
                        match = False
                        break
            if match:
                result.append(plane)
        return result

    def delete(self, item: Aeroplane) -> bool:
        """Удалить самолет по ICAO24."""
        data = self._load_data()
        original_len = len(data)
        data = [d for d in data if d["icao24"] != item._icao24]
        if len(data) < original_len:
            self._save_data(data)
            return True
        return False
