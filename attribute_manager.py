"""
Модуль для управления атрибутами данных
"""

from typing import List, Dict, Callable


class AttributeManager:
    """Класс для управления атрибутами данных"""

    def __init__(self, data: List[Dict]):
        self.data = data

    def add_field(self, field_name: str, field_func: Callable) -> 'AttributeManager':
        """
        Добавляет новое поле ко всем элементам данных

        Args:
            field_name: Название нового поля
            field_func: Функция, вычисляющая значение поля

        Returns:
            self для цепочки вызовов
        """
        for item in self.data:
            item[field_name] = field_func(item)
        return self

    def get_missing_values(self) -> Dict[str, Dict[str, float]]:
        """
        Возвращает информацию о пропущенных значениях
        """
        if not self.data:
            return {}

        total_count = len(self.data)
        missing_info: Dict[str, Dict[str, float]] = {}

        all_fields: set[str] = set()
        for item in self.data:
            all_fields.update(item.keys())

        for field in all_fields:
            null_count = len([
                item for item in self.data
                if field not in item or item[field] is None
                ])
        missing_info[field] = {
               'count': null_count,
               'ratio': null_count / total_count if total_count > 0 else 0
           }

        return missing_info


def create_field_calculator(data: List[Dict]) -> AttributeManager:
    """
    Создает менеджер атрибутов для данных

    Args:
        data: Список словарей

    Returns:
        AttributeManager instance
    """
    return AttributeManager(data)
