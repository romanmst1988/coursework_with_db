from dataclasses import dataclass
from typing import Optional


@dataclass
class Company:
    """Модель компании"""

    name: str
    description: Optional[str]
    url: Optional[str]
    hh_id: Optional[str] = None
    db_id: Optional[int] = None


@dataclass
class Vacancy:
    """Модель вакансии"""

    title: str
    company_id: int
    salary_from: Optional[int]
    salary_to: Optional[int]
    currency: Optional[str]
    url: str
    published_date: Optional[str]
