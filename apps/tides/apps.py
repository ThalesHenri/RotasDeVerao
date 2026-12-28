import sys
import threading
import time

from django.apps import AppConfig


class TidesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.tides"
    verbose_name = "Tábua da maré"

    def ready(self):
        if "test" in sys.argv:
            return

        import os

        runmain = os.environ.get("RUN_MAIN")
        if runmain not in (None, "true"):
            return

        def worker():
            from apps.tides.services import TideEntryService

            while True:
                TideEntryService().sync_now()
                time.sleep(24 * 60 * 60)

        thread = threading.Thread(target=worker, name="tabua-mare-sync", daemon=True)
        thread.start()
