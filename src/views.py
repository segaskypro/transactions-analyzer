"""
Функции для веб-страниц.
"""
import logging
from datetime import datetime
from typing import Any, Dict

import pandas as pd


def main_page(date_time: str, excel_filepath: str = "data/operations.xlsx") -> Dict[str, Any]:
    """
    Генерация JSON для главной страницы.

    Args:
        date_time: Дата в формате 'YYYY-MM-DD HH:MM:SS'
        excel_filepath: Путь к Excel файлу с транзакциями

    Returns:
        JSON ответ
    """
    logger = logging.getLogger(__name__)
    logger.info(f"Генерация главной страницы для даты: {date_time}")

    # Проверяем формат даты
    try:
        input_date = datetime.strptime(date_time, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        error_msg = f"Неверный формат даты. Ожидается: 'YYYY-MM-DD HH:MM:SS', " f"получено: '{date_time}'"
        logger.error(error_msg)
        raise ValueError(error_msg)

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

    try:
        # Загружаем данные из Excel
        df = pd.read_excel(excel_filepath)
        logger.info(f"Загружено {len(df)} транзакций из файла: {excel_filepath}")

        # Преобразуем даты
        df["Дата операции"] = pd.to_datetime(df["Дата операции"])

        # Фильтруем данные с начала месяца по указанную дату
        start_of_month = input_date.replace(day=1, hour=0, minute=0, second=0)
        filtered_df = df[(df["Дата операции"] >= start_of_month) & (df["Дата операции"] <= input_date)]

        # 1. Данные по картам
        cards_data = []
        if "Номер карты" in filtered_df.columns:
            # Группируем по последним 4 цифрам карты
            for card in filtered_df["Номер карты"].unique():
                card_transactions = filtered_df[filtered_df["Номер карты"] == card]
                total_spent = card_transactions["Сумма операции"].sum()
                cashback = total_spent / 100  # 1% кешбэк

                cards_data.append(
                    {
                        "last_digits": str(card)[-4:] if len(str(card)) >= 4 else str(card),
                        "total_spent": round(float(total_spent), 2),
                        "cashback": round(float(cashback), 2),
                    }
                )

        # 2. Топ-5 транзакций по сумме платежа
        top_transactions = []
        if not filtered_df.empty and "Сумма платежа" in filtered_df.columns:
            top_5 = filtered_df.nlargest(5, "Сумма платежа")
            for _, row in top_5.iterrows():
                top_transactions.append(
                    {
                        "date": row["Дата операции"].strftime("%d.%m.%Y"),
                        "amount": float(row["Сумма платежа"]),
                        "category": str(row.get("Категория", "Не указана")),
                        "description": str(row.get("Описание", "Без описания")),
                    }
                )

        # 3. Курсы валют (заглушка - в реальности нужно API)
        currency_rates = [{"currency": "USD", "rate": 75.50}, {"currency": "EUR", "rate": 85.20}]

        # 4. Акции (заглушка - в реальности нужно API)
        stock_prices = [
            {"stock": "AAPL", "price": 150.12},
            {"stock": "GOOGL", "price": 2742.39},
            {"stock": "MSFT", "price": 296.71},
        ]

        logger.info(
            f"Сгенерирована главная страница: {len(cards_data)} карт, " f"{len(top_transactions)} топ-транзакций"
        )

        return {
            "greeting": greeting,
            "cards": cards_data,
            "top_transactions": top_transactions,
            "currency_rates": currency_rates,
            "stock_prices": stock_prices,
        }

    except FileNotFoundError:
        error_msg = f"Файл не найден: {excel_filepath}"
        logger.error(error_msg)
        # Возвращаем заглушку если файла нет
        return {"greeting": greeting, "cards": [], "top_transactions": [], "currency_rates": [], "stock_prices": []}
    except Exception as e:
        error_msg = f"Ошибка при обработке данных: {e}"
        logger.error(error_msg)
        raise
