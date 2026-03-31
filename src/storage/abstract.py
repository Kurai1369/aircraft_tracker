"""Модуль с абстрактным классом для работы с файловыми хранилищами."""

from abc import ABC, abstractmethod
from typing import Any, List

from src.models.aeroplane import Aeroplane


class FileStorageABC(ABC):
    """Абстрактный базовый класс для файловых хранилищ."""

    @abstractmethod
    def add(self, item: Aeroplane) -> bool:
        """
        Добавить самолет в хранилище.

        :param item: Объект Aeroplane
        :return: True если добавлено, False если уже существует
        """
        pass

    @abstractmethod
    def get_all(self) -> List[Aeroplane]:
        """
        Получить все самолеты из хранилища.

        :return: Список объектов Aeroplane
        """
        pass

    @abstractmethod
    def get_by_criteria(self, **criteria: Any) -> List[Aeroplane]:
        """
        Получить самолеты по указанным критериям.

        :param criteria: Критерии фильтрации (например, country='Russia')
        :return: Список отфильтрованных объектов Aeroplane
        """
        pass

    @abstractmethod
    def delete(self, item: Aeroplane) -> bool:
        """
        Удалить самолет из хранилища.

        :param item: Объект Aeroplane для удаления
        :return: True если удалено, False если не найдено
        """
        pass
