# backend/scraper/base.py
from abc import ABC, abstractmethod

class JobContent:
    def __init__(self, title: str, company: str, description: str, url: str):
        self.title = title
        self.company = company
        self.description = description
        self.url = url

class Scraper(ABC):
    @abstractmethod
    def can_handle(self, url: str) -> bool:
        pass

    @abstractmethod
    def scrape(self, url: str) -> JobContent:
        pass