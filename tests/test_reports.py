"""Тесты для модуля reports."""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
import pandas as pd
import json

try:
    from src import reports
except ImportError:
    import reports


# Фикстура для тестовых данных
@pytest.fixture
def sample_dataframe():
    """Фикстура с тестовым DataFrame."""
    return pd.DataFrame({
        "Дата операции": ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"],
        "Сумма операции": [1000, 2000, 1500, 3000, 2500],
        "Категория": ["Еда", "Транспорт", "Еда", "Развлечения", "Транспорт"]
    })


def test_spending_by_weekday_structure(sample_dataframe):
    """Тест структуры отчета."""
    result_json = reports.spending_by_weekday(sample_dataframe)
    result = json.loads(result_json)  # Парсим JSON строку

    assert isinstance(result, dict)
    assert "status" in result
    assert "report_name" in result
    assert "period" in result
    assert "average_spending_by_weekday" in result
    assert result["status"] == "success"


def test_spending_by_weekday_content(sample_dataframe):
    """Тест содержания отчета."""
    result_json = reports.spending_by_weekday(sample_dataframe)
    result = json.loads(result_json)  # Парсим JSON строку

    # Проверяем что есть данные по дням недели
    assert len(result["average_spending_by_weekday"]) == 7
    assert "Понедельник" in result["average_spending_by_weekday"]
    assert "Вторник" in result["average_spending_by_weekday"]