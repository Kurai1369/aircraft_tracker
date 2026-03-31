"""Модуль с абстрактным классом для работы с внешними API."""

from abc import ABC, abstractmethod
from typing import Any, Dict

import requests


class APIAdapterABC(ABC):
    """Абстрактный базовый класс для адаптеров внешних API."""

    @abstractmethod
    def _connect(self, url: str, **kwargs: Any) -> requests.Response:
        """
        Подключиться к API и отправить запрос.

        :param url: Базовый URL для запроса
        :param kwargs: Дополнительные параметры для requests
        :return: Объект ответа requests
        :raises requests.RequestException: При ошибке запроса
        """
        pass

    @abstractmethod
    def get_data(self, country: str) -> Dict[str, Any]:
        """Получить данные о самолетах для указанной страны."""
        pass
