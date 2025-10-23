import json
import logging
from typing import List
from datetime import datetime
from models.data_models import VKRWork

class VKRJSONStorage:
    def __init__(self, output_path: str):
        self.output_path = output_path
        
    def save_works(self, works: List[VKRWork]):
        """Сохраняет работы в JSON файл"""
        data = []
        for work in works:
            work_data = self._serialize_work(work)
            data.append(work_data)
            
        with open(self.output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2, default=str)
            
        logging.info(f"Сохранено {len(data)} работ в {self.output_path}")
    
    def _serialize_work(self, work: VKRWork) -> dict:
        """Сериализует объект работы в словарь"""
        return {
            'metadata': {
                'parsed_at': work.parsed_at,
                'source_url': work.source_url
            },
            'basic_info': {
                'title': work.title,
                'department': work.department,
                'specialty_code': work.specialty_code,
                'education_level': work.education_level,
                'year': work.year,
                'status': work.status,
                'submission_date': work.submission_date,
                'defense_date': work.defense_date,
                'grade': work.grade
            },
            'student': {
                'full_name': work.student.full_name,
                'student_id': work.student.student_id,
                'group': work.student.group
            },
            'supervisor': {
                'full_name': work.supervisor.full_name,
                'position': work.supervisor.position,
                'department': work.supervisor.department
            },
            'commission': [
                {
                    'full_name': member.full_name,
                    'position': member.position,
                    'role': member.role
                } for member in work.commission
            ],
            'documents': [
                {
                    'type': doc.type,
                    'url': doc.url,
                    'file_name': doc.file_name,
                    'local_path': doc.local_path,
                    'download_date': doc.download_date
                } for doc in work.documents
            ],
            'urls': {
                'work_url': work.work_url,
                'public_url': work.public_url
            }
        }