"""
Конфигурации для обработки данных о лауреатах
"""

from json_dict_processing import create_processor
from prizes_configs import prize_processor


def process_year(year_string):
    """
    Извлекает год из строки даты (формат "YYYY-MM-DD")
    """
    if year_string and isinstance(year_string, str) and len(year_string) >= 4:
        try:
            return int(year_string[:4])
        except (ValueError, TypeError):
            return None
    return None


# Конфиг для людей-лауреатов
CONFIG_PERSON = {
    'id': ['id'],
    'name': ['knownName', 'en'],
    'gender': ['gender'],
    'birth_year': (['birth', 'date'], process_year),
    'country_birth': ['birth', 'place', 'country', 'en'],
    'country_now': ['birth', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor())
}

# Конфиг для организаций-лауреатов
CONFIG_ORG = {
    'id': ['id'],
    'name': ['orgName', 'en'],
    'founded_year': (['founded', 'date'], process_year),
    'country_founded': ['founded', 'place', 'country', 'en'],
    'country_now': ['founded', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor())
}


def person_processor():
    """
    Создает процессор для данных о людях-лауреатах
    """
    return create_processor(CONFIG_PERSON, list_processor=False)


def org_processor():
    """
    Создает процессор для данных об организациях-лауреатах
    """
    return create_processor(CONFIG_ORG, list_processor=False)


def process_persons(laureate_data):
    """Обрабатывает данные о людях-лауреатах"""
    processor = person_processor()
    return processor(laureate_data)


def process_orgs(laureate_data):
    """Обрабатывает данные об организациях-лауреатах"""
    processor = org_processor()
    return processor(laureate_data)
