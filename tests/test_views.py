"""Тесты для модуля views."""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
import json

try:
    from src import views
except ImportError:
    import views


def test_main_page_greeting_day():
    """Тест приветствия для дня."""
    result = views.main_page("2024-01-15 14:00:00")
    assert result["greeting"] == "Добрый день"


def test_main_page_greeting_morning():
    """Тест приветствия для утра."""
    result = views.main_page("2024-01-15 08:00:00")
    assert result["greeting"] == "Доброе утро"


def test_main_page_returns_json():
    """Тест что функция возвращает JSON-совместимый словарь."""
    result = views.main_page("2024-01-15 12:00:00")

    # Проверяем структуру JSON
    assert "greeting" in result
    assert "cards" in result
    assert "top_transactions" in result
    assert "currency_rates" in result
    assert "stock_prices" in result

    # Проверяем что можно сериализовать в JSON
    json_str = json.dumps(result, ensure_ascii=False)
    assert isinstance(json_str, str)
    assert len(json_str) > 0


def test_main_page_api_integration():
    """Тест что функция использует API для валют и акций."""
    result = views.main_page("2024-01-15 12:00:00")

    # Проверяем структуру данных API
    assert isinstance(result["currency_rates"], list)
    assert isinstance(result["stock_prices"], list)

    if len(result["currency_rates"]) > 0:
        currency = result["currency_rates"][0]
        assert "currency" in currency
        assert "rate" in currency

    if len(result["stock_prices"]) > 0:
        stock = result["stock_prices"][0]
        assert "stock" in stock
        assert "price" in stock