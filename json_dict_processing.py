"""
Модуль для обработки вложенных JSON-словарей
"""


def extract_nested_value(obj, keys):
    """
    Извлекает значение из вложенных структур данных по цепочке ключей

    Args:
        obj: Вложенный словарь или список
        keys: Список ключей для последовательного доступа

    Returns:
        Извлеченное значение (None если ключ не найден)
    """
    try:
        current = obj
        for key in keys:
            if isinstance(current, dict) and key in current:
                current = current[key]
            elif (isinstance(current, list) and
                  isinstance(key, int) and 0 <= key < len(current)):
                current = current[key]
            else:
                return None
        return current
    except (TypeError, KeyError, IndexError):
        return None


def process_dictionary_with_config(dictionary, config):
    """
    Обрабатывает один словарь согласно словарю-конфигу

    Args:
        dictionary: Исходный словарь для обработки
        config: Конф словарь вида {атрибут: (путь, функция_обработки)}

    Returns:
        Плоский словарь с обработанными данными
    """
    result = {}

    for attribute, config_value in config.items():
        if isinstance(config_value, tuple) and len(config_value) == 2:
            # Случай с обработкой: (путь, функция)
            path_list, processing_func = config_value
            raw_value = extract_nested_value(dictionary, path_list)
            result[attribute] = (
                processing_func(raw_value) if raw_value is not None else None
            )
        elif isinstance(config_value, list):
            # Случай без обработки: просто путь
            result[attribute] = extract_nested_value(dictionary, config_value)
        else:
            raise ValueError(
                f"Некорректный формат конфига для атрибута {attribute}"
            )

    return result


def process_list_of_dicts_with_config(list_of_dicts, config):
    """
    Обрабатывает список словарей согласно конфигу

    Args:
        list_of_dicts: Список словарей для обработки
        config: Конфигурационный словарь

    Returns:
        Список плоских словарей с обработанными данными
    """
    if not isinstance(list_of_dicts, list):
        return []

    return [process_dictionary_with_config(item, config) for item in list_of_dicts]


def create_processor(config, list_processor=False):
    """
    Создает готовый процессор с предзагруженной конфигурацией

    Args:
        config: Конфигурационный словарь
        list_processor: Флаг, указывающий на обработку списков

    Returns:
        Функция-процессор с предустановленным конфигом
    """
    if list_processor:
        def processor(data):
            return process_list_of_dicts_with_config(data, config)
    else:
        def processor(data):
            return process_dictionary_with_config(data, config)

    return processor
