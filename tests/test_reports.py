"""Тесты для модуля reports."""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import json
from unittest.mock import mock_open, patch
import pandas as pd
import pytest

try:
    from src import reports
except ImportError:
    import reports


@pytest.fixture
def sample_dataframe():
    """Фикстура с тестовым DataFrame."""
    return pd.DataFrame({
        "Дата операции": ["2024-01-01", "2024-01-02"],
        "Сумма операции": [1000, 2000],
        "Категория": ["Еда", "Транспорт"]
    })


def test_spending_by_weekday_structure(sample_dataframe):
    """Тест структуры отчета."""
    result = reports.spending_by_weekday(sample_dataframe)

    assert isinstance(result, dict)
    assert "status" in result
    assert "function" in result
    assert "date" in result
    assert result["function"] == "spending_by_weekday"