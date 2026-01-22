"""
Утилиты для работы с данными.
"""
import logging
from typing import Any, Dict, List

import pandas as pd


def load_transactions_from_excel(filepath: str) -> pd.DataFrame:
    """
    Загрузка данных из Excel файла.

    Args:
        filepath: Путь к Excel файлу

    Returns:
        DataFrame с транзакциями
    """
    logger = logging.getLogger(__name__)
    logger.info(f"Загрузка данных из файла: {filepath}")

    try:
        df = pd.read_excel(filepath)
        logger.info(f"Успешно загружено {len(df)} строк из {filepath}")
        return df
    except Exception as e:
        logger.error(f"Ошибка при загрузке файла {filepath}: {e}")
        raise


def convert_df_to_list(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """
    Конвертация DataFrame в список словарей.

    Args:
        df: DataFrame с транзакциями

    Returns:
        Список словарей с транзакциями
    """
    # Преобразуем с правильными типами
    records = df.to_dict(orient="records")
    # Конвертируем ключи в строки если нужно
    result: List[Dict[str, Any]] = []
    for record in records:
        str_record: Dict[str, Any] = {}
        for key, value in record.items():
            str_record[str(key)] = value
        result.append(str_record)
    return result
