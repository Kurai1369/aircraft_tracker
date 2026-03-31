"""Тесты для хранилища JSON."""

import pytest

from src.models.aeroplane import Aeroplane
from src.storage.json_storage import JSONStorage


@pytest.fixture
def temp_storage(tmp_path):
    """Фикстура для временного хранилища."""
    return JSONStorage(filename="test.json", data_dir=str(tmp_path))


@pytest.fixture
def sample_aeroplane():
    """Фикстура с тестовым самолетом."""
    return Aeroplane(icao24="abc123", callsign="TEST1", country="Russia", altitude=10000, velocity=250.0)


class TestJSONStorage:
    """Тесты класса JSONStorage."""

    def test_add_and_get(self, temp_storage, sample_aeroplane):
        """Тест добавления и получения самолета."""
        assert temp_storage.add(sample_aeroplane) is True
        assert temp_storage.add(sample_aeroplane) is False  # дубликат

        all_planes = temp_storage.get_all()
        assert len(all_planes) == 1
        assert all_planes[0].callsign == "TEST1"

    def test_get_by_criteria(self, temp_storage, sample_aeroplane):
        """Тест фильтрации по критериям."""
        temp_storage.add(sample_aeroplane)
        result = temp_storage.get_by_criteria(country="Russia")
        assert len(result) == 1
        assert result[0].callsign == "TEST1"

        # Несуществующий критерий
        empty = temp_storage.get_by_criteria(country="USA")
        assert len(empty) == 0

    def test_delete(self, temp_storage, sample_aeroplane):
        """Тест удаления самолета."""
        temp_storage.add(sample_aeroplane)
        assert temp_storage.delete(sample_aeroplane) is True
        assert temp_storage.delete(sample_aeroplane) is False  # уже удалён
        assert len(temp_storage.get_all()) == 0

    def test_file_persistence(self, tmp_path):
        """Тест сохранения данных между запусками."""
        storage1 = JSONStorage(filename="persist.json", data_dir=str(tmp_path))
        plane = Aeroplane("def456", "PERSIST", "USA", 5000, 180.0)
        storage1.add(plane)

        # Новый экземпляр должен видеть данные
        storage2 = JSONStorage(filename="persist.json", data_dir=str(tmp_path))
        assert len(storage2.get_all()) == 1
        assert storage2.get_all()[0].icao24 == "def456"
