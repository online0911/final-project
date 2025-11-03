"""
Модуль с агрегационными функциями для анализа данных
"""

import statistics
from typing import List, Any, Callable, Dict
from collections import Counter


def mean(values: List[Any]) -> float | None:
    """Среднее значение"""
    try:
        return statistics.mean(values)
    except (statistics.StatisticsError, TypeError):
        return None


def median(values: List[Any]) -> float | None:
    """Медианное значение"""
    try:
        return statistics.median(values)
    except (statistics.StatisticsError, TypeError):
        return None


def max_value(values: List[Any]) -> Any:
    """Максимальное значение"""
    try:
        return max(values)
    except (ValueError, TypeError):
        return None


def min_value(values: List[Any]) -> Any:
    """Минимальное значение"""
    try:
        return min(values)
    except (ValueError, TypeError):
        return None


def count_items(values: List[Any]) -> int:
    """Количество элементов"""
    return len(values)


def top_n(values: List[Any], n: int = 5) -> List[Any]:
    """
    Возвращает топ-N значений

    Args:
        values: Список значений
        n: Количество топовых элементов

    Returns:
        Список топ-N значений
    """
    if not values:
        return []

    counter = Counter(values)
    return counter.most_common(n)


def aggregate_data(
    data: List[Dict],
    group_field: str,
    target_field: str,
    agg_funcs: Dict[str, Callable]
) -> Dict[Any, Dict[str, Any]]:
    """
    Агрегирует данные по полю группировки
    """
    from dataset_helpers import group_by_attributes

    grouped_data = group_by_attributes(data, [group_field])
    result: Dict[Any, Dict[str, Any]] = {}

    for group_key, group_items in grouped_data.items():
        group_value = group_key[0]
        target_values = [
            item[target_field] for item in group_items
            if target_field in item and item[target_field] is not None
        ]

        if not target_values:
            continue

        result[group_value] = {}
        for metric_name, agg_func in agg_funcs.items():
            result[group_value][metric_name] = agg_func(target_values)

    return result
