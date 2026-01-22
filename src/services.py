"""
Сервисы анализа транзакций.
"""
import logging
from typing import Any, Dict, List


def simple_search(query: str, transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Простой поиск по транзакциям.

    Args:
        query: Строка для поиска
        transactions: Список транзакций

    Returns:
        Список найденных транзакций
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
    return results
