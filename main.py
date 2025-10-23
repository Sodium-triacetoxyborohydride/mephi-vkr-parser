#!/usr/bin/env python3
"""
Парсер выпускных квалификационных работ НИЯУ МИФИ
"""

import sys
import os
import logging

# Добавляем корневую директорию в путь для импортов
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import Config
from parsers.mephi_parser import MEPHIVKRParser
from storage.json_storage import VKRJSONStorage
from storage.postgres_storage import VKRPostgresStorage

def setup_logging():
    """Настраивает логирование"""
    os.makedirs('logs', exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(Config.storage.log_file),
            logging.StreamHandler()
        ]
    )

def main():
    """Основная функция парсера"""
    setup_logging()
    logging.info("Запуск парсера ВКР МИФИ")
    
    # Создаем директории
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    
    # Инициализация компонентов
    parser = MEPHIVKRParser(Config.parser.base_url, Config)
    json_storage = VKRJSONStorage(Config.storage.json_output_path)
    
    all_works = []
    
    # Парсим все целевые группы
    for group_url in Config.target_groups:
        logging.info(f"Обрабатываем группу: {group_url}")
        works = parser.parse_work_list(group_url)
        all_works.extend(works)
        
        # Парсим детальную информацию для каждой работы
        for work in works:
            if work.work_url:
                details = parser.parse_work_details(work.work_url)
                # TODO: обновить work данными из details
    
    # Сохраняем результаты
    json_storage.save_works(all_works)
    
    # Сохраняем в PostgreSQL если настроено
    if Config.database.password != "password":  # если пароль не дефолтный
        db_storage = VKRPostgresStorage(Config.database.__dict__)
        db_storage.save_works_batch(all_works)
    
    logging.info(f"Парсинг завершен. Обработано {len(all_works)} работ")

if __name__ == "__main__":
    main()