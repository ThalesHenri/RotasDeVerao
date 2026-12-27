from datetime import date

from django.db.models import QuerySet

from apps.core.repositories import BaseRepository
from apps.tides.models import TideEntry


class TideEntryRepository(BaseRepository[TideEntry]):
    model = TideEntry

    def list_between(self, start: date, end: date) -> QuerySet:
        return self.model.objects.filter(date__range=(start, end))
