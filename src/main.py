"""
Главный модуль приложения.
"""
import json
import logging


def setup_logging() -> None:
    """Настройка логирования."""
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")


def main() -> None:
    """Основная функция."""
    setup_logging()
    logger = logging.getLogger(__name__)

    logger.info("Запуск приложения для анализа транзакций")

    try:
        # Импортируем наши модули
        import reports
        import services
        import views

        print("=" * 50)
        print("ПРИЛОЖЕНИЕ ДЛЯ АНАЛИЗА ТРАНЗАКЦИЙ")
        print("=" * 50)

        # Тестируем модули
        print("\n1. Тестирование главной страницы...")
        main_result = views.main_page("2024-01-15 12:00:00")
        print(f"   Результат: {json.dumps(main_result, ensure_ascii=False)}")

        print("\n2. Тестирование поиска...")
        test_data = [
            {"Описание": "Кафе Москва", "Категория": "Рестораны"},
            {"Описание": "Супермаркет", "Категория": "Продукты"},
        ]
        search_result = services.simple_search("кафе", test_data)
        print(f"   Найдено транзакций: {len(search_result)}")

        print("\n3. Тестирование отчетов...")
        import pandas as pd

        df = pd.DataFrame({"test": [1, 2, 3]})
        report_result = reports.spending_by_weekday(df)
        print(f"   Отчет создан: {report_result['status']}")

        print("\n" + "=" * 50)
        print("Все модули работают корректно!")
        print("=" * 50)

        logger.info("Приложение завершило работу успешно")

    except Exception as e:
        logger.error(f"Ошибка: {e}")
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()
