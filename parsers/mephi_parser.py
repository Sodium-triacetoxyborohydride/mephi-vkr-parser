from parsers.base_parser import BaseParser
from models.data_models import VKRWork, Student, Supervisor, CommissionMember, VKRDocument
from bs4 import BeautifulSoup
import logging
from typing import List, Optional
from urllib.parse import urljoin
import re


class MEPHIVKRParser(BaseParser):
    def parse_work_list(self, url: str) -> List[VKRWork]:
        """Парсит страницу со списком работ группы"""
        logging.info(f"Парсим список работ с {url}")
        
        response = self.make_request(url)
        if not response:
            return []
            
        soup = BeautifulSoup(response.text, 'html.parser')
        works = []
        
        # Поиск таблицы с работами
        work_table = soup.find('table', class_='table')
        if not work_table:
            logging.error("Таблица работ не найдена")
            return works
            
        # Парсим строки таблицы
        rows = work_table.find('tbody').find_all('tr')
        for row in rows:
            work = self._parse_work_row(row)
            if work:
                works.append(work)
                
        logging.info(f"Найдено {len(works)} работ")
        return works
    
    def _parse_work_row(self, row) -> Optional[VKRWork]:
        """Парсит строку таблицы с информацией о работе"""
        try:
            cells = row.find_all('td')
            if len(cells) < 6:
                return None
            
            # Извлекаем данные из ячеек
            student_info = self._parse_student_info(cells[1])
            title_info = self._parse_title_info(cells[2])
            supervisor_name = cells[3].get_text(strip=True)
            student_id = cells[4].get_text(strip=True)
            status = cells[5].get_text(strip=True)
            
            if not student_info or not title_info:
                return None
                
            # Создаем объекты
            student = Student(
                full_name=student_info['name'],
                student_id=student_id,
                group="Б21-504"  # TODO: извлечь из заголовка страницы
            )
            
            supervisor = Supervisor(full_name=supervisor_name)
            
            work = VKRWork(
                title=title_info['title'],
                student=student,
                supervisor=supervisor,
                status=status,
                work_url=title_info['url'],
                source_url=self.base_url
            )
            
            return work
            
        except Exception as e:
            logging.error(f"Ошибка парсинга строки работы: {e}")
            return None
    
    def _parse_student_info(self, cell):
        """Парсит информацию о студенте"""
        name_link = cell.find('a')
        if name_link:
            return {
                'name': name_link.get_text(strip=True),
                'url': urljoin(self.base_url, name_link.get('href', ''))
            }
        return None
    
    def _parse_title_info(self, cell):
        """Парсит информацию о теме работы"""
        title_link = cell.find('a')
        if title_link:
            return {
                'title': title_link.get_text(strip=True),
                'url': urljoin(self.base_url, title_link.get('href', ''))
            }
        return None
    
    def parse_work_details(self, work_url: str) -> Optional[dict]:
        """Парсит детальную страницу работы"""
        # TODO: Реализовать парсинг детальной информации
        # - Комиссия
        # - Документы
        # - Даты защиты
        # - Оценка
        return {}