import requests
from bs4 import BeautifulSoup
import time
import logging
from abc import ABC, abstractmethod
from typing import List, Optional
from urllib.parse import urljoin

class BaseParser(ABC):
    def __init__(self, base_url: str, config):
        self.base_url = base_url
        self.config = config
        self.session = requests.Session()
        self.setup_session()
        
    def setup_session(self):
        """Настраивает HTTP сессию"""
        self.session.headers.update({
            'User-Agent': self.config.parser.user_agent
        })
        self.session.timeout = self.config.parser.timeout
    
    @abstractmethod
    def parse_work_list(self, url: str) -> List:
        """Парсит список работ - должен быть реализован в дочерних классах"""
        pass
    
    @abstractmethod
    def parse_work_details(self, work_url: str):
        """Парсит детальную информацию о работе"""
        pass
    
    def make_request(self, url: str, method: str = 'GET', **kwargs):
        """Выполняет HTTP запрос с обработкой ошибок"""
        for attempt in range(self.config.parser.max_retries):
            try:
                response = self.session.request(method, url, **kwargs)
                response.raise_for_status()
                return response
            except requests.RequestException as e:
                logging.warning(f"Попытка {attempt + 1} не удалась: {e}")
                if attempt < self.config.parser.max_retries - 1:
                    time.sleep(self.config.parser.delay_between_requests * (attempt + 1))
                else:
                    raise
        
        return None