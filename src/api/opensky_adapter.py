"""Модуль с реализацией адаптера для OpenSky Network и Nominatim."""

from typing import Any, Dict, List, Optional, cast

import requests

from src.api.abstract import APIAdapterABC


class OpenSkyAdapter(APIAdapterABC):
    """Адаптер для получения данных о самолетах через OpenSky API."""

    __slots__ = ("_nominatim_url", "_opensky_url", "_user_agent")

    def __init__(self, user_agent: str = "aircraft-tracker/1.0") -> None:
        """
        Инициализировать адаптер.

        :param user_agent: User-Agent для запросов к Nominatim
        """
        self._nominatim_url = "https://nominatim.openstreetmap.org/search"
        self._opensky_url = "https://opensky-network.org/api/states/all"
        self._user_agent = user_agent

    def _connect(self, url: str, **kwargs: Any) -> requests.Response:
        """
        Отправить GET-запрос к указанному URL.

        :param url: URL для запроса
        :param kwargs: Параметры для requests.get()
        :return: Объект Response
        :raises requests.RequestException: При ошибке запроса
        :raises ValueError: При неверном статус-коде
        """
        response = requests.get(url, **kwargs)
        if response.status_code != 200:
            raise ValueError(f"Request failed with status {response.status_code}: {response.text}")
        return response

    def _get_country_bounds(self, country: str) -> Optional[List[str]]:
        """
        Получить географические границы страны через Nominatim API.

        :param country: Название страны
        :return: Список [min_lat, max_lat, min_lon, max_lon] или None
        """
        headers = {"User-Agent": self._user_agent}
        params = {"country": country, "format": "json", "limit": 1}

        response = self._connect(self._nominatim_url, params=params, headers=headers)
        data = cast(List[Dict[str, Any]], response.json())

        if not data or "boundingbox" not in data[0]:
            return None
        return cast(List[str], data[0].get("boundingbox")) if data[0].get("boundingbox") else None

    def get_data(self, country: str) -> Dict[str, Any]:
        """
        Получить данные о самолетах в воздушном пространстве страны.

        :param country: Название страны
        :return: Словарь с данными API OpenSky
        :raises ValueError: Если страна не найдена или запрос не удался
        """
        bounds = self._get_country_bounds(country)
        if not bounds:
            raise ValueError(f"Country '{country}' not found in Nominatim")

        params = {
            "lamin": bounds[0],  # min latitude
            "lamax": bounds[1],  # max latitude
            "lomin": bounds[2],  # min longitude
            "lomax": bounds[3],  # max longitude
        }

        response = self._connect(self._opensky_url, params=params)
        return cast(Dict[str, Any], response.json())
