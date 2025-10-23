import os
from dataclasses import dataclass
from typing import List

@dataclass
class DatabaseConfig:
    host: str = "localhost"
    port: int = 5432
    name: str = "mephi_vkr"
    user: str = "postgres"
    password: str = "password"
    
    @property
    def connection_string(self):
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"

@dataclass
class ParserConfig:
    base_url: str = "https://pdf.mephi.ru"
    timeout: int = 30
    delay_between_requests: float = 1.0
    max_retries: int = 3
    user_agent: str = "MEPHI VKR Parser Bot 1.0"

@dataclass
class StorageConfig:
    json_output_path: str = "data/raw/vkr_data.json"
    downloaded_files_path: str = "data/raw/documents"
    log_file: str = "logs/parser.log"

class Config:
    database = DatabaseConfig()
    parser = ParserConfig()
    storage = StorageConfig()
    
    # Список URL групп для парсинга
    target_groups = [
        "https://pdf.mephi.ru/attestations/246334",  # Б21-504
        # Добавь другие группы здесь
    ]