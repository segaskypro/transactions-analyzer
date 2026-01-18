"""
Функции для веб-страниц.
"""
from datetime import datetime


def main_page(date_time: str) -> dict:
    """
    Генерация JSON для главной страницы.

    Args:
        date_time: Дата в формате 'YYYY-MM-DD HH:MM:SS'

    Returns:
        JSON ответ
    """
    # Проверяем формат даты
    try:
        input_date = datetime.strptime(date_time, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        raise ValueError(f"Неверный формат даты. Ожидается: 'YYYY-MM-DD HH:MM:SS', получено: '{date_time}'")

    # Определяем приветствие по времени
    hour = input_date.hour
    if 5 <= hour < 12:
        greeting = "Доброе утро"
    elif 12 <= hour < 18:
        greeting = "Добрый день"
    elif 18 <= hour < 23:
        greeting = "Добрый вечер"
    else:
        greeting = "Доброй ночи"

    return {
        "greeting": greeting,
        "cards": [],
        "top_transactions": [],
        "currency_rates": [],
        "stock_prices": []
    }