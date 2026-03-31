"""Тесты для API-адаптера."""

from unittest.mock import Mock, patch

import pytest

from src.api.opensky_adapter import OpenSkyAdapter


class TestOpenSkyAdapter:
    """Тесты адаптера OpenSky."""

    def test_connect_success(self):
        adapter = OpenSkyAdapter()
        with patch("requests.get") as mock_get:
            mock_response = Mock()
            mock_response.status_code = 200
            mock_get.return_value = mock_response
            result = adapter._connect("https://test.com")
            assert result == mock_response

    def test_connect_failure(self):
        adapter = OpenSkyAdapter()
        with patch("requests.get") as mock_get:
            mock_response = Mock()
            mock_response.status_code = 404
            mock_response.text = "Not Found"
            mock_get.return_value = mock_response
            with pytest.raises(ValueError, match="404"):
                adapter._connect("https://test.com")
