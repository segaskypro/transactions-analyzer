"""Тесты для модуля views."""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
try:
    from src import views
except ImportError:
    import views


def test_main_page_greeting_day():
    """Тест приветствия для дня."""
    try:
        from src import views
    except ImportError:
        import views

    result = views.main_page("2024-01-15 14:00:00")
    assert result["greeting"] == "Добрый день"


def test_main_page_greeting_morning():
    """Тест приветствия для утра."""
    try:
        from src import views
    except ImportError:
        import views

    result = views.main_page("2024-01-15 08:00:00")
    assert result["greeting"] == "Доброе утро"