# Замени первые строки на:
"""
Функции для веб-страниц.
"""


def main_page(date_time: str) -> dict:
    """
    Генерация JSON для главной страницы.

    Args:
        date_time: Дата в формате 'YYYY-MM-DD HH:MM:SS'

    Returns:
        JSON ответ
    """
    return {
        "greeting": "Р”РѕР±СЂС‹Р№ РґРµРЅСЊ",
        "cards": [],
        "top_transactions": [],
        "currency_rates": [],
        "stock_prices": [],
    }
