from apps.contact.models import ContactMessage
from apps.core.repositories import BaseRepository


class ContactMessageRepository(BaseRepository[ContactMessage]):
    model = ContactMessage

    def list_unanswered(self):
        return self.model.objects.filter(is_answered=False)
