"""Тесты для класса Aeroplane."""

import pytest

from src.models.aeroplane import Aeroplane


class TestAeroplaneValidation:
    """Тесты валидации данных."""

    def test_valid_initialization(self):
        plane = Aeroplane(icao24="abc123", callsign="AFL123", country="Russia", altitude=10000, velocity=250.5)
        assert plane.callsign == "AFL123"
        assert plane.altitude == 10000.0

    def test_invalid_icao24(self):
        with pytest.raises(ValueError):
            Aeroplane("invalid", "TEST", "USA", 1000, 100)

    def test_negative_altitude(self):
        with pytest.raises(ValueError):
            Aeroplane("abc123", "TEST", "USA", -100, 100)


class TestAeroplaneComparison:
    """Тесты сравнения самолетов."""

    def test_comparison_by_altitude(self):
        p1 = Aeroplane("aaa111", "A1", "USA", 5000, 200)
        p2 = Aeroplane("bbb222", "B2", "UK", 10000, 150)
        assert p1 < p2
        assert p2 > p1

    def test_equality_by_icao24(self):
        p1 = Aeroplane("abc123", "A1", "USA", 5000, 200)
        p2 = Aeroplane("abc123", "B2", "UK", 8000, 180)
        assert p1 == p2

    def test_from_opensky_state_valid(self):
        """Тест создания из валидного состояния OpenSky."""
        state = [
            "abc123",
            "TEST1 ",
            "Russia",  # icao24, callsign, country
            1234567890,
            1234567890,  # time_position, last_contact
            37.6173,
            55.7558,  # longitude, latitude
            10000.0,  # baro_altitude
            False,  # on_ground
            250.0,  # velocity
            90.0,  # true_track
            0.0,  # vertical_rate
            None,  # sensors
            10000.0,  # geo_altitude
            "1234",  # squawk
            False,  # spi
            0,  # position_source
        ]
        plane = Aeroplane.from_opensky_state(state)
        assert plane is not None
        assert plane.callsign == "TEST1"
        assert plane.altitude == 10000.0

    def test_from_opensky_state_invalid(self):
        """Тест создания из невалидного состояния."""
        assert Aeroplane.from_opensky_state([]) is None
        assert Aeroplane.from_opensky_state(["short"]) is None

    def test_comparison_magic_methods(self):
        """Тест магических методов сравнения."""
        p1 = Aeroplane("aaa111", "A1", "R", 5000, 200)
        p2 = Aeroplane("bbb222", "B2", "R", 10000, 200)

        assert p1 < p2
        assert p2 > p1
        assert p1 <= p2
        assert p2 >= p1
        assert p1 != p2

    def test_str_repr(self):
        """Тест строкового представления."""
        plane = Aeroplane("abc123", "TEST", "Russia", 10000, 250.0)
        assert "TEST" in str(plane)
        assert "10000" in str(plane)
        assert "Aeroplane" in repr(plane)
