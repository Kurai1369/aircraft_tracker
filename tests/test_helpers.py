"""Тесты для вспомогательных функций."""

import pytest

from src.models.aeroplane import Aeroplane
from src.utils.helpers import (
    filter_by_altitude_range,
    filter_by_country,
    format_aeroplane_output,
    get_top_n,
    sort_by_altitude,
)


@pytest.fixture
def sample_planes():
    """Фикстура со списком тестовых самолетов."""
    return [
        Aeroplane("aaa111", "A1", "Russia", 10000, 250.0),
        Aeroplane("bbb222", "B2", "USA", 5000, 300.0),
        Aeroplane("ccc333", "C3", "Germany", 15000, 200.0),
    ]


class TestHelpers:
    """Тесты вспомогательных функций."""

    def test_filter_by_country(self, sample_planes):
        """Тест фильтрации по стране."""
        result = filter_by_country(sample_planes, ["Russia", "USA"])
        assert len(result) == 2
        assert all(p.country in ["Russia", "USA"] for p in result)

    def test_filter_by_altitude_range(self, sample_planes):
        """Тест фильтрации по диапазону высот."""
        result = filter_by_altitude_range(sample_planes, 6000, 12000)
        assert len(result) == 1
        assert result[0].altitude == 10000

    def test_sort_by_altitude(self, sample_planes):
        """Тест сортировки по высоте."""
        # По убыванию (по умолчанию)
        sorted_desc = sort_by_altitude(sample_planes)
        assert sorted_desc[0].altitude == 15000
        assert sorted_desc[-1].altitude == 5000

        # По возрастанию
        sorted_asc = sort_by_altitude(sample_planes, reverse=False)
        assert sorted_asc[0].altitude == 5000

    def test_get_top_n(self, sample_planes):
        """Тест получения топ-N."""
        top2 = get_top_n(sample_planes, 2, key=lambda x: x.altitude)
        assert len(top2) == 2
        assert top2[0].altitude == 15000
        assert top2[1].altitude == 10000

    def test_format_output(self, sample_planes):
        """Тест форматирования вывода."""
        plane = sample_planes[0]
        output = format_aeroplane_output(plane)
        assert "A1" in output
        assert "Russia" in output
        assert "10000" in output
        assert "250.0" in output
