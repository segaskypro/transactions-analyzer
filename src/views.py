"""
Функции для веб-страниц.
"""
import json
import logging
from datetime import datetime
from typing import Dict, Any, List

import pandas as pd
import requests


def get_currency_rates_from_api(currencies: List[str]) -> List[Dict[str, Any]]:
    """
    Получение курсов валют через API.

    Args:
        currencies: Список валют для получения курса

    Returns:
        Список словарей с курсами валют
    """
    logger = logging.getLogger(__name__)
    logger.info(f"Получение курсов валют: {currencies}")

    currency_rates = []

    try:
        # Используем бесплатный API (пример - exchangerate-api.com)
        # В реальном проекте нужно получить API key и добавить в .env
        response = requests.get("https://api.exchangerate-api.com/v4/latest/RUB", timeout=10)
        if response.status_code == 200:
            data = response.json()
            rates = data.get("rates", {})

            for currency in currencies:
                if currency in rates:
                    rate = round(1 / rates[currency], 2)  # Конвертируем из RUB в валюту
                    currency_rates.append({"currency": currency, "rate": rate})
                else:
                    # Заглушка если валюта не найдена
                    currency_rates.append({"currency": currency, "rate": 75.50 if currency == "USD" else 85.20})
        else:
            logger.warning("API валют недоступно, использую заглушки")
            # Заглушки при ошибке API
            for currency in currencies:
                currency_rates.append({"currency": currency, "rate": 75.50 if currency == "USD" else 85.20})

    except Exception as e:
        logger.error(f"Ошибка при получении курсов валют: {e}")
        # Заглушки при исключении
        for currency in currencies:
            currency_rates.append({"currency": currency, "rate": 75.50 if currency == "USD" else 85.20})

    return currency_rates


def get_stock_prices_from_api(stocks: List[str]) -> List[Dict[str, Any]]:
    """
    Получение цен акций через API (заглушка).

    Args:
        stocks: Список акций

    Returns:
        Список словарей с ценами акций
    """
    logger = logging.getLogger(__name__)
    logger.info(f"Получение цен акций: {stocks}")

    # В реальном проекте использовать финансовые API (Alpha Vantage, Yahoo Finance и т.д.)
    # Здесь заглушка для примера

    stock_prices = []
    stock_data = {"AAPL": 150.12, "AMZN": 3173.18, "GOOGL": 2742.39, "MSFT": 296.71, "TSLA": 1007.08}

    for stock in stocks:
        price = stock_data.get(stock, 0.0)
        stock_prices.append({"stock": stock, "price": price})

    return stock_prices


def load_user_settings() -> Dict[str, Any]:
    """
    Загрузка пользовательских настроек из JSON файла.

    Returns:
        Словарь с настройками пользователя
    """
    logger = logging.getLogger(__name__)

    try:
        with open("user_settings.json", "r", encoding="utf-8") as f:
            settings = json.load(f)
            logger.info("Пользовательские настройки загружены")
            # Явно указываем тип возвращаемого значения
            result: Dict[str, Any] = {
                "user_currencies": settings.get("user_currencies", ["USD", "EUR"]),
                "user_stocks": settings.get("user_stocks", ["AAPL", "AMZN", "GOOGL", "MSFT", "TSLA"])
            }
            return result
    except FileNotFoundError:
        logger.warning("Файл user_settings.json не найден, использую настройки по умолчанию")
        return {
            "user_currencies": ["USD", "EUR"],
            "user_stocks": ["AAPL", "AMZN", "GOOGL", "MSFT", "TSLA"]
        }
    except json.JSONDecodeError as e:
        logger.error(f"Ошибка при чтении user_settings.json: {e}")
        raise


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

        # 3. Загружаем настройки пользователя
        user_settings = load_user_settings()

        # 4. Получаем курсы валют через API
        currency_rates = get_currency_rates_from_api(user_settings.get("user_currencies", ["USD", "EUR"]))

        # 5. Получаем цены акций через API
        stock_prices = get_stock_prices_from_api(
            user_settings.get("user_stocks", ["AAPL", "AMZN", "GOOGL", "MSFT", "TSLA"])
        )

        logger.info(
            f"Сгенерирована главная страница: {len(cards_data)} карт, " f"{len(top_transactions)} топ-транзакций"
        )

        # Создаем JSON структуру
        result = {
            "greeting": greeting,
            "cards": cards_data,
            "top_transactions": top_transactions,
            "currency_rates": currency_rates,
            "stock_prices": stock_prices,
        }

        # Валидируем что результат можно сериализовать в JSON
        json.dumps(result, ensure_ascii=False)

        return result

    except FileNotFoundError:
        error_msg = f"Файл не найден: {excel_filepath}"
        logger.error(error_msg)
        # Возвращаем заглушку если файла нет
        return {"greeting": greeting, "cards": [], "top_transactions": [], "currency_rates": [], "stock_prices": []}
    except Exception as e:
        error_msg = f"Ошибка при обработке данных: {e}"
        logger.error(error_msg)
        raise
