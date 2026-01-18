"""
РЎРµСЂРІРёСЃС‹ Р°РЅР°Р»РёР·Р° С‚СЂР°РЅР·Р°РєС†РёР№.
"""


def simple_search(query: str, transactions: list) -> list:
    """
    РџСЂРѕСЃС‚РѕР№ РїРѕРёСЃРє РїРѕ С‚СЂР°РЅР·Р°РєС†РёСЏРј.

    Args:
        query: РЎС‚СЂРѕРєР° РґР»СЏ РїРѕРёСЃРєР°
        transactions: РЎРїРёСЃРѕРє С‚СЂР°РЅР·Р°РєС†РёР№

    Returns:
        РЎРїРёСЃРѕРє РЅР°Р№РґРµРЅРЅС‹С… С‚СЂР°РЅР·Р°РєС†РёР№
    """
    results = []
    for transaction in transactions:
        # Замени строки 19-22 на:
        if "Описание" in transaction and query.lower() in str(transaction["Описание"]).lower():
            results.append(transaction)
        elif "Категория" in transaction and query.lower() in str(transaction["Категория"]).lower():
            results.append(transaction)
    return results
