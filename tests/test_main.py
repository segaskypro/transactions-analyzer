"""Тесты для главного модуля."""
from unittest.mock import patch
import sys
import os


def test_main_runs():
    """Тест что main запускается без ошибок."""
    # Добавляем путь к src в sys.path если его там нет
    src_path = os.path.join(os.path.dirname(__file__), '..', 'src')
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

    # Теперь импортируем main
    try:
        from src import main
    except ImportError:
        # Если все еще не работает, пробуем прямой импорт
        import main

    # Патчим всё, что может вызвать проблемы
    with patch('main.setup_logging'):
        with patch('main.logging'):
            # Патчим внутренние импорты
            with patch('main.reports') as mock_reports:
                with patch('main.views') as mock_views:
                    with patch('main.services') as mock_services:
                        with patch('main.pd'):
                            with patch('builtins.print'):
                                # Настраиваем возвращаемые значения
                                mock_views.main_page.return_value = {"test": "data"}
                                mock_services.simple_search.return_value = []
                                mock_reports.spending_by_weekday.return_value = {"status": "success"}

                                # Вызываем main
                                try:
                                    main.main()
                                    assert True
                                except Exception as e:
                                    # Если есть исключение, тест падает
                                    assert False, f"main() вызвал исключение: {e}"