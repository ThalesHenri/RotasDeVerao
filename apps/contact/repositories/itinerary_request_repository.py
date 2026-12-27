from apps.contact.models import ItineraryRequest
from apps.core.repositories import BaseRepository


class ItineraryRequestRepository(BaseRepository[ItineraryRequest]):
    model = ItineraryRequest

    def list_by_status(self, status: str):
        return self.model.objects.filter(status=status)
