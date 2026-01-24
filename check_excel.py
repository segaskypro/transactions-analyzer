"""
Скрипт для проверки структуры Excel файла.
"""
import pandas as pd
import sys
import os


def check_excel_structure():
    """Проверяем структуру Excel файла."""

    # Путь к файлу
    filepath = "data/operations.xlsx"

    # Проверяем существует ли файл
    if not os.path.exists(filepath):
        print(f"❌ Файл не найден: {filepath}")
        print("Пожалуйста, убедитесь что файл operations.xlsx находится в папке data/")

        # Создаем тестовый файл для проверки
        print("\nСоздаю тестовый файл для проверки...")
        os.makedirs("data", exist_ok=True)

        # Создаем тестовые данные
        test_data = pd.DataFrame({
            "Дата операции": ["2024-01-01", "2024-01-02", "2024-01-03"],
            "Дата платежа": ["2024-01-01", "2024-01-02", "2024-01-03"],
            "Номер карты": ["1234567812345814", "1234567812347512", "1234567812345814"],
            "Статус": ["OK", "OK", "OK"],
            "Сумма операции": [100.50, 200.30, 150.75],
            "Валюта операции": ["RUB", "RUB", "RUB"],
            "Сумма платежа": [100.50, 200.30, 150.75],
            "Валюта платежа": ["RUB", "RUB", "RUB"],
            "Кешбэк": [1.01, 2.00, 1.51],
            "Категория": ["Супермаркеты", "Рестораны", "Транспорт"],
            "MCC": [5411, 5812, 4121],
            "Описание": ["Пятерочка", "Кафе Москва", "Такси Яндекс"],
            "Бонусы (включая кешбэк)": [1.01, 2.00, 1.51],
            "Округление на «Инвесткопилку»": [0.50, 0.70, 0.25],
            "Сумма операции с округлением": [101.00, 201.00, 151.00]
        })

        test_data.to_excel(filepath, index=False)
        print(f"✅ Создан тестовый файл: {filepath}")
        filepath = "data/operations.xlsx"

    try:
        # Читаем файл
        print(f"\n📊 Чтение файла: {filepath}")
        df = pd.read_excel(filepath)

        print(f"\n✅ Файл успешно прочитан")
        print(f"📈 Количество строк: {len(df)}")
        print(f"📊 Количество колонок: {len(df.columns)}")

        print("\n📋 СТРУКТУРА ФАЙЛА:")
        print("=" * 50)
        for i, column in enumerate(df.columns, 1):
            print(f"{i:2}. {column}")

        print("\n📝 ПЕРВЫЕ 3 СТРОКИ:")
        print(df.head(3).to_string())

        # Проверяем необходимые колонки
        required_columns = ["Дата операции", "Сумма операции", "Номер карты", "Категория", "Описание"]
        missing_columns = [col for col in required_columns if col not in df.columns]

        if missing_columns:
            print(f"\n⚠️  ВНИМАНИЕ: Отсутствуют важные колонки: {missing_columns}")
        else:
            print(f"\n✅ Все необходимые колонки присутствуют")

        return df.columns.tolist()

    except Exception as e:
        print(f"\n❌ Ошибка при чтении файла: {e}")
        return None


if __name__ == "__main__":
    check_excel_structure()