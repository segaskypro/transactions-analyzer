"""Тесты для модуля services с фикстурами."""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
import json
try:
    from src import services
except ImportError:
    import services


# Фикстура для тестовых данных
@pytest.fixture
def sample_transactions():
    """Фикстура с тестовыми транзакциями."""
    return [
        {"Описание": "Кафе Москва", "Категория": "Рестораны", "Сумма": 500},
        {"Описание": "Супермаркет Пятерочка", "Категория": "Продукты", "Сумма": 1500},
    ]


def test_simple_search_found(sample_transactions):
    """Тест успешного поиска."""
    result_json = services.simple_search("кафе", sample_transactions)
    result = json.loads(result_json)  # Парсим JSON строку
    assert len(result) == 1
    assert result[0]["Описание"] == "Кафе Москва"