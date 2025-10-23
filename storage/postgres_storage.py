import psycopg2
import logging
from typing import List
from config.database import CREATE_TABLES_SQL
from models.data_models import VKRWork

class VKRPostgresStorage:
    def __init__(self, connection_params):
        self.connection_params = connection_params
        self._ensure_tables_exist()
    
    def _ensure_tables_exist(self):
        """Создает таблицы если они не существуют"""
        try:
            with psycopg2.connect(**self.connection_params) as conn:
                with conn.cursor() as cur:
                    for table_name, create_sql in CREATE_TABLES_SQL.items():
                        cur.execute(create_sql)
                    conn.commit()
                logging.info("Таблицы БД проверены/созданы")
        except Exception as e:
            logging.error(f"Ошибка создания таблиц: {e}")
            raise
    
    def save_work(self, work: VKRWork):
        """Сохраняет одну работу в БД"""
        # Реализация сохранения в PostgreSQL
        # (код из предыдущего ответа)
        pass
    
    def save_works_batch(self, works: List[VKRWork]):
        """Сохраняет несколько работ в БД"""
        for work in works:
            self.save_work(work)