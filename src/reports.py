"""
Модуль отчетов.
"""
import json
import logging
from datetime import datetime, timedelta
from typing import Any, Callable, Dict, Optional

import pandas as pd


def report_decorator(filename: Optional[str] = None) -> Callable:
    """Декоратор для функций отчетов."""

    def decorator(func: Callable) -> Callable:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            result = func(*args, **kwargs)

            output_file = filename
            if output_file is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_file = f"report_{func.__name__}_{timestamp}.json"

            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(result, f, ensure_ascii=False, indent=2)

            logger = logging.getLogger(__name__)
            logger.info(f"Отчет сохранен в файл: {output_file}")

            return result

        return wrapper

    return decorator


@report_decorator()
def spending_by_weekday(transactions: pd.DataFrame, date: Optional[str] = None) -> Dict[str, Any]:
    """
    Отчет по тратам по дням недели за последние 3 месяца.

    Args:
        transactions: DataFrame с транзакциями
        date: Дата отсчета (по умолчанию текущая)

    Returns:
        Словарь со средними тратами по дням недели
    """
    logger = logging.getLogger(__name__)
    logger.info("Генерация отчета 'Траты по дням недели'")

    try:
        # Преобразуем дату
        if date is None:
            end_date = datetime.now()
        else:
            end_date = datetime.strptime(date, "%Y-%m-%d")

        # Вычисляем дату 3 месяца назад
        start_date = end_date - timedelta(days=90)

        # Проверяем необходимые колонки
        required_columns = ["Дата операции", "Сумма операции"]
        for col in required_columns:
            if col not in transactions.columns:
                raise ValueError(f"Отсутствует колонка '{col}' в данных")

        # Преобразуем дату и фильтруем данные
        transactions["Дата операции"] = pd.to_datetime(transactions["Дата операции"])
        filtered_data = transactions[
            (transactions["Дата операции"] >= start_date) & (transactions["Дата операции"] <= end_date)
        ]

        # Извлекаем день недели (0=понедельник, 6=воскресенье)
        filtered_data["День недели"] = filtered_data["Дата операции"].dt.dayofweek

        # Список дней недели
        days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

        # Рассчитываем средние траты по дням недели
        result = {}
        for day_num, day_name in enumerate(days):
            day_data = filtered_data[filtered_data["День недели"] == day_num]
            if len(day_data) > 0:
                avg_spending = day_data["Сумма операции"].mean()
                result[day_name] = round(float(avg_spending), 2)
            else:
                result[day_name] = 0.0

        logger.info(f"Отчет сгенерирован успешно. Период: {start_date.date()} - {end_date.date()}")

        return {
            "status": "success",
            "report_name": "Траты по дням недели",
            "period": {"start_date": start_date.strftime("%Y-%m-%d"), "end_date": end_date.strftime("%Y-%m-%d")},
            "average_spending_by_weekday": result,
        }

    except Exception as e:
        logger.error(f"Ошибка при генерации отчета: {e}")
        return {"status": "error", "error": str(e)}
