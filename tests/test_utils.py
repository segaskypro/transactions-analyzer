"""Тесты для модуля utils."""
import pytest
import pandas as pd
from unittest.mock import patch, mock_open
import json


def test_load_transactions_from_excel():
    """Тест загрузки данных из Excel."""
    # Мокаем pandas.read_excel
    with patch('pandas.read_excel') as mock_read:
        mock_read.return_value = pd.DataFrame({"test": [1, 2, 3]})

        # Импортируем функцию
        try:
            from src import utils
        except ImportError:
            import utils

        result = utils.load_transactions_from_excel("test.xlsx")

        assert isinstance(result, pd.DataFrame)
        mock_read.assert_called_once_with("test.xlsx")


def test_load_transactions_from_excel_error():
    """Тест ошибки при загрузке данных."""
    with patch('pandas.read_excel', side_effect=Exception("File not found")):
        try:
            from src import utils
        except ImportError:
            import utils

        with pytest.raises(Exception):
            utils.load_transactions_from_excel("nonexistent.xlsx")