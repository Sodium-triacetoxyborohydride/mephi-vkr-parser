from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class Student:
    full_name: str
    student_id: str
    group: str
    
@dataclass
class Supervisor:
    full_name: str
    position: Optional[str] = None
    department: Optional[str] = None
    
@dataclass
class CommissionMember:
    full_name: str
    position: str
    role: str  # председатель, член комиссии, секретарь

@dataclass
class VKRDocument:
    type: str  # 'explanatory_note', 'review', 'supervisor_review', 'presentation'
    url: str
    file_name: Optional[str] = None
    local_path: Optional[str] = None
    download_date: Optional[datetime] = None

@dataclass
class VKRWork:
    # Основная информация
    title: str
    student: Student
    supervisor: Supervisor
    commission: List[CommissionMember] = field(default_factory=list)
    
    # Документы
    documents: List[VKRDocument] = field(default_factory=list)
    
    # Метаданные
    department: Optional[str] = None
    specialty_code: Optional[str] = None
    education_level: Optional[str] = None
    year: Optional[int] = None
    status: Optional[str] = None
    submission_date: Optional[str] = None
    defense_date: Optional[str] = None
    grade: Optional[str] = None
    
    # Ссылки
    work_url: Optional[str] = None
    public_url: Optional[str] = None
    
    # Технические поля
    parsed_at: Optional[datetime] = None
    source_url: Optional[str] = None
    
    def add_document(self, doc_type: str, url: str, file_name: str = None):
        """Добавляет документ к работе"""
        document = VKRDocument(
            type=doc_type,
            url=url,
            file_name=file_name
        )
        self.documents.append(document)
    
    def get_document(self, doc_type: str) -> Optional[VKRDocument]:
        """Возвращает документ указанного типа"""
        for doc in self.documents:
            if doc.type == doc_type:
                return doc
        return None