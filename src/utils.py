"""
Утилиты для работы с данными.
"""
from typing import Any


def load_transactions_from_excel(filepath: str) -> Any:
    """Загрузка данных из Excel файла."""
    import pandas as pd

    return pd.read_excel(filepath)
