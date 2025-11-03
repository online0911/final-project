"""
Модуль для работы с наборами данных (аналоги pandas без pandas)
"""

from collections import defaultdict
from typing import List, Dict, Tuple, Any


def filter_data(data: List[Dict], conditions: Dict[str, Any]) -> List[Dict]:
    """
    Фильтрует список словарей по условиям (аналог SQL WHERE)

    Args:
        data: Список словарей для фильтрации
        conditions: Словарь {поле: значение} или {поле: функция_условия}

    Returns:
        Отфильтрованный список словарей
    """
    if not data:
        return []

    filtered = []
    for item in data:
        match = True
        for field, condition in conditions.items():
            if field not in item:
                match = False
                break

            if callable(condition):
                # Условие - функция
                if not condition(item[field]):
                    match = False
                    break
            else:
                # Простое сравнение значения
                if item[field] != condition:
                    match = False
                    break

        if match:
            filtered.append(item)

    return filtered


def group_by_attributes(
    data: List[Dict],
    group_keys: List[str]
) -> Dict[Tuple, List[Dict]]:
    """
    Группирует данные по указанным атрибутам (аналог SQL GROUP BY)

    Args:
        data: Список словарей для группировки
        group_keys: Список ключей для группировки

    Returns:
        Словарь {кортеж_значений: список_элементов}
    """
    grouped = defaultdict(list)

    for item in data:
        key_parts = []
        for key in group_keys:
            if key in item:
                key_parts.append(item[key])
            else:
                key_parts.append(None)

        grouped[tuple(key_parts)].append(item)

    return dict(grouped)


def select_fields(data: List[Dict], fields: List[str]) -> List[Dict]:
    """
    Выбирает только указанные поля из данных (аналог SQL SELECT)

    Args:
        data: Список словарей
        fields: Список полей для выборки

    Returns:
        Список словарей только с указанными полями
    """
    return [{field: item.get(field) for field in fields} for item in data]


def unique_values(data: List[Dict], field: str) -> List[Any]:
    """
    Возвращает уникальные значения поля

    Args:
        data: Список словарей
        field: Поле для анализа

    Returns:
        Список уникальных значений
    """
    values = [
        item[field] for item in data
        if field in item and item[field] is not None
    ]
    return list(set(values))


def count_by_field(data: List[Dict], field: str) -> Dict[Any, int]:
    """
    Подсчитывает количество элементов по значениям поля
    """
    counts: Dict[Any, int] = defaultdict(int)
    for item in data:
        if field in item and item[field] is not None:
            counts[item[field]] += 1
    return dict(counts)
