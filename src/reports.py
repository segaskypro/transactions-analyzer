import json
from datetime import datetime
from typing import Any, Callable, Dict, Optional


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

            return result

        return wrapper

    return decorator


@report_decorator()
def spending_by_weekday(transactions: Any, date: Optional[str] = None) -> Dict[str, Any]:
    """Отчет по тратам по дням недели."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")

    return {"status": "Отчет успешно сгенерирован", "function": "spending_by_weekday", "date": date}
