"""
Сервисы анализа транзакций.
"""
import json
import logging
from typing import Any, Dict, List


def simple_search(query: str, transactions: List[Dict[str, Any]]) -> str:
    """
    Простой поиск по транзакциям.

    Args:
        query: Строка для поиска
        transactions: Список транзакций

    Returns:
        JSON строка с найденными транзакциями
    """
    logger = logging.getLogger(__name__)
    logger.info(f"Выполнение поиска по запросу: '{query}'")

    results = []
    for transaction in transactions:
        # Ищем в описании
        if "Описание" in transaction and query.lower() in str(transaction["Описание"]).lower():
            results.append(transaction)
        # Ищем в категории
        elif "Категория" in transaction and query.lower() in str(transaction["Категория"]).lower():
            results.append(transaction)

    logger.info(f"Найдено {len(results)} транзакций")

    # Возвращаем JSON строку
    return json.dumps(results, ensure_ascii=False, indent=2)
