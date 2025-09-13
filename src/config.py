import os

from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME", "hh_vacancies"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "Kucher05"),
}

HH_API_URL = "https://api.hh.ru/"
COMPANIES = [
    "Яндекс",
    "Сбер",
    "Тинькофф",
    "Ozon",
    "VK",
    "Лаборатория Касперского",
    "МТС",
    "Билайн",
    "МегаФон",
    "Ростелеком",
]
