"""
Главный модуль приложения.
"""
import json
import logging

import pandas as pd

# Импортируем наши модули
import reports
import views
import services


def setup_logging() -> None:
    """Настройка логирования."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )


def main() -> None:
    """Основная функция."""
    setup_logging()
    logger = logging.getLogger(__name__)

    logger.info("Запуск приложения для анализа транзакций")

    try:
        print("=" * 50)
        print("ПРИЛОЖЕНИЕ ДЛЯ АНАЛИЗА ТРАНЗАКЦИЙ")
        print("=" * 50)

        # Тестируем модули
        print("\n1. Тестирование главной страницы...")
        main_result = views.main_page("2024-01-15 12:00:00")
        print(f"   Приветствие: {main_result['greeting']}")
        print(f"   Карт: {len(main_result['cards'])}")
        print(f"   Топ транзакций: {len(main_result['top_transactions'])}")

        print("\n2. Тестирование поиска...")
        test_data = [
            {"Описание": "Кафе Москва", "Категория": "Рестораны", "Сумма операции": 500},
            {"Описание": "Супермаркет", "Категория": "Продукты", "Сумма операции": 1500},
        ]
        search_result_json = services.simple_search("кафе", test_data)
        search_result = json.loads(search_result_json)
        print(f"   Найдено транзакций: {len(search_result)}")

        print("\n3. Тестирование отчетов...")
        df = pd.DataFrame({
            "Дата операции": ["2024-01-01", "2024-01-02", "2024-01-03"],
            "Сумма операции": [100, 200, 300],
            "Категория": ["Еда", "Транспорт", "Еда"]
        })
        report_result_json = reports.spending_by_weekday(df)
        report_result = json.loads(report_result_json)  # Парсим JSON строку
        print(f"   Отчет: {report_result['report_name']}")
        print(f"   Статус: {report_result['status']}")

        print("\n" + "=" * 50)
        print("Все модули работают корректно!")
        print("=" * 50)

        logger.info("Приложение завершило работу успешно")

    except Exception as e:
        logger.error(f"Ошибка: {e}")
        print(f"Ошибка: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
