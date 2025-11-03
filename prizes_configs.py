"""
Конфигурации для обработки данных о призах
"""

from json_dict_processing import create_processor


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


# Конфиг для призов
CONFIG_PRIZE = {
    'prize_amount': ['prizeAmount'],
    'prize_amount_adjusted': ['prizeAmountAdjusted'],
    'award_year': (['awardYear'], process_year),
    'category_en': ['category', 'en'],
    'prize_status': ['prizeStatus']
}


def prize_processor():
    """
    Создает процессор для обработки списков призов
    """
    return create_processor(CONFIG_PRIZE, list_processor=True)
