from django.core.management.base import BaseCommand

from apps.tides.services import TideEntryService


class Command(BaseCommand):
    help = "Atualiza a tábua da maré da API para os próximos dias"

    def handle(self, *args, **options):
        records = TideEntryService().sync_now(force=True)
        self.stdout.write(self.style.SUCCESS(f"{records} registros de maré atualizados."))
