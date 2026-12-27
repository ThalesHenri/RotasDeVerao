"""Agrupa os registros de maré por dia para montar a tabela da página."""
from collections import OrderedDict
from datetime import date, timedelta
from typing import Optional

from django.utils import timezone

from apps.tides.repositories import TideEntryRepository


class TideEntryService:
    DEFAULT_DAYS = 14
    OFFICIAL_SOURCE_URL = "https://www.marinha.mil.br/chm/tabuas-de-mare"

    def __init__(self, repository: Optional[TideEntryRepository] = None):
        self.repository = repository or TideEntryRepository()

    def get_upcoming_by_day(self, start: Optional[date] = None, days: int = DEFAULT_DAYS) -> "OrderedDict[date, list]":
        """Retorna {data: [registros...]} dos próximos `days` dias."""
        start = start or timezone.localdate()
        entries = self.repository.list_between(start, start + timedelta(days=days - 1))
        grouped: OrderedDict = OrderedDict()
        for entry in entries:
            grouped.setdefault(entry.date, []).append(entry)
        return grouped
