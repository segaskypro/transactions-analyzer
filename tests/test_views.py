"""Тесты для модуля views с использованием Mock."""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from unittest.mock import Mock, patch
import pytest

# Импортируем views
try:
    from src import views
except ImportError:
    # Для случая когда запускаем из tests/
    import sys

    sys.path.append('..')
    import views


def test_main_page_structure():
    """Тест структуры ответа главной страницы."""
    result = views.main_page("2024-01-15 12:00:00")

    assert isinstance(result, dict)
    assert "greeting" in result
    assert "cards" in result
    assert "top_transactions" in result
    assert "currency_rates" in result
    assert "stock_prices" in result


def test_main_page_invalid_date_format():
    """Тест обработки неверного формата даты."""
    with pytest.raises(ValueError):
        views.main_page("invalid-date")


# Исправим путь для patch
@patch('src.views.datetime' if 'src' in sys.modules else 'views.datetime')
def test_main_page_greeting_morning(mock_datetime):
    """Тест приветствия для утра."""
    # Создаем mock для datetime.strptime
    mock_date = Mock()
    mock_date.hour = 8
    mock_datetime.strptime.return_value = mock_date

    result = views.main_page("2024-01-15 08:00:00")
    assert result["greeting"] == "Доброе утро"


@patch('src.views.datetime' if 'src' in sys.modules else 'views.datetime')
def test_main_page_greeting_evening(mock_datetime):
    """Тест приветствия для вечера."""
    mock_date = Mock()
    mock_date.hour = 20
    mock_datetime.strptime.return_value = mock_date

    result = views.main_page("2024-01-15 20:00:00")
    assert result["greeting"] == "Добрый вечер"