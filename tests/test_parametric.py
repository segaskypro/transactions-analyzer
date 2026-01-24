"""
Параметризованные тесты для модулей.
"""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
import pandas as pd
import json
from datetime import datetime

try:
    from src import views, services, reports
except ImportError:
    import views, services, reports


# Параметризованные тесты для главной страницы
@pytest.mark.parametrize("date_time,expected_greeting", [
    ("2024-01-15 08:00:00", "Доброе утро"),
    ("2024-01-15 14:00:00", "Добрый день"),
    ("2024-01-15 20:00:00", "Добрый вечер"),
    ("2024-01-15 02:00:00", "Доброй ночи"),
])
def test_main_page_greeting_parametric(date_time, expected_greeting):
    """Параметризованный тест приветствий главной страницы."""
    result = views.main_page(date_time, "data/operations.xlsx")
    assert result["greeting"] == expected_greeting


# Параметризованные тесты для поиска
@pytest.mark.parametrize("query,expected_count", [
    ("кафе", 1),
    ("супермаркет", 1),
    ("москва", 1),
    ("несуществующий", 0),
])
def test_simple_search_parametric(query, expected_count):
    """Параметризованный тест простого поиска."""
    test_data = [
        {"Описание": "Кафе Москва", "Категория": "Рестораны", "Сумма операции": 500},
        {"Описание": "Супермаркет Пятерочка", "Категория": "Продукты", "Сумма операции": 1500},
    ]

    result_json = services.simple_search(query, test_data)
    results = json.loads(result_json)  # Парсим JSON
    assert len(results) == expected_count


# Параметризованные тесты для отчетов
@pytest.mark.parametrize("category,expected_status", [
    ("Супермаркеты", "success"),
    ("Рестораны", "success"),
    ("Несуществующая категория", "success"),  # Должен вернуть успех с пустыми данными
])
def test_spending_by_category_parametric(category, expected_status):
    """Параметризованный тест отчета по категориям."""
    df = pd.DataFrame({
        "Дата операции": ["2024-01-01", "2024-01-02", "2024-01-03"],
        "Сумма операции": [100, 200, 300],
        "Категория": ["Супермаркеты", "Рестораны", "Супермаркеты"]
    })

    result_json = reports.spending_by_category(df, category)
    result = json.loads(result_json)  # Парсим JSON
    assert result["status"] == expected_status


# Параметризованные тесты по датам
@pytest.mark.parametrize("date_input", [
    None,  # Текущая дата
    "2024-01-15",
    "2023-12-01",
])
def test_spending_by_weekday_dates_parametric(date_input):
    """Параметризованный тест отчета по разным датам."""
    df = pd.DataFrame({
        "Дата операции": ["2024-01-01", "2024-01-02", "2024-01-03"],
        "Сумма операции": [100, 200, 300],
        "Категория": ["Еда", "Транспорт", "Еда"]
    })

    if date_input:
        result_json = reports.spending_by_weekday(df, date_input)
    else:
        result_json = reports.spending_by_weekday(df)

    result = json.loads(result_json)  # Парсим JSON
    assert result["status"] == "success"
    assert "average_spending_by_weekday" in result
    assert len(result["average_spending_by_weekday"]) == 7  # 7 дней недели


# Тест JSON валидации - ИСПРАВЛЕННАЯ ВЕРСИЯ
@pytest.mark.parametrize("function_name,function_call,parse_json", [
    ("main_page", lambda: views.main_page("2024-01-15 12:00:00"), False),  # Возвращает словарь
    ("simple_search", lambda: services.simple_search("test", []), True),  # Возвращает JSON строку
    ("spending_by_weekday", lambda: reports.spending_by_weekday(
        pd.DataFrame({"Дата операции": ["2024-01-01"], "Сумма операции": [100]})
    ), True),  # Возвращает JSON строку
])
def test_json_output_parametric(function_name, function_call, parse_json):
    """Параметризованный тест что все функции возвращают валидный JSON."""
    result = function_call()

    if parse_json:
        # Для функций, возвращающих JSON строку
        assert isinstance(result, str)
        parsed = json.loads(result)
        assert parsed is not None
    else:
        # Для функций, возвращающих словарь (views.main_page)
        assert isinstance(result, dict)
        # Проверяем что словарь можно сериализовать в JSON
        json_str = json.dumps(result, ensure_ascii=False)
        assert isinstance(json_str, str)
        assert len(json_str) > 0