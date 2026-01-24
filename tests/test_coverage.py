"""
Дополнительные тесты для улучшения покрытия кода.
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
import pandas as pd
import json
try:
    from src import views, services, utils, reports
except ImportError:
    import views, services, utils, reports


def test_views_file_not_found():
    """Тест обработки отсутствия файла в views."""
    result = views.main_page("2024-01-15 12:00:00", "nonexistent_file.xlsx")
    # main_page возвращает словарь
    assert isinstance(result, dict)
    assert result["greeting"] == "Добрый день"
    assert result["cards"] == []
    assert result["top_transactions"] == []


def test_services_empty_transactions():
    """Тест поиска в пустом списке транзакций."""
    result_json = services.simple_search("test", [])
    result = json.loads(result_json)  # Парсим JSON строку в список
    assert result == []


def test_utils_load_excel_error():
    """Тест обработки ошибки загрузки Excel."""
    with pytest.raises(Exception):
        utils.load_transactions_from_excel("nonexistent.xlsx")


def test_reports_error_handling():
    """Тест обработки ошибок в отчетах."""
    # Создаем DataFrame без нужных колонок
    df = pd.DataFrame({"wrong_column": [1, 2, 3]})
    result_json = reports.spending_by_weekday(df)
    result = json.loads(result_json)  # Парсим JSON строку в словарь
    assert result["status"] == "error"
    assert "error" in result