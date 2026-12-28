"""Agrupa os registros de maré por dia para montar a tabela da página."""
from collections import OrderedDict
from datetime import date, datetime, timedelta
from typing import Optional

from django.core.cache import cache
from django.utils import timezone

from apps.core.services.tabuaMare_service import TabuaMareService
from apps.tides.models import TideEntry, TideSyncState

from apps.tides.repositories import TideEntryRepository


class TideEntryService:
    DEFAULT_DAYS = 14
    OFFICIAL_SOURCE_URL = "https://www.marinha.mil.br/chm/tabuas-de-mare"

    def __init__(self, repository: Optional[TideEntryRepository] = None):
        self.repository = repository or TideEntryRepository()

    def get_sync_status(self) -> dict:
        state, _ = TideSyncState.objects.get_or_create(pk=1)
        if not TideEntry.objects.exists() and state.status != "loading":
            state.status = "loading"
            state.processed = 0
            state.percent = 0
            state.save(update_fields=["status", "processed", "percent", "updated_at"])
        return {
            "status": state.status,
            "processed": state.processed,
            "total": state.total,
            "percent": state.percent,
        }

    def sync_now(self, start: Optional[date] = None, days: int = DEFAULT_DAYS, force: bool = False) -> int:
        """Executa a sincronização em segundo plano sem bloquear uma página."""
        start = start or timezone.localdate()
        state, _ = TideSyncState.objects.get_or_create(pk=1)
        if not force and state.status == "loading":
            try:
                stale_limit = timezone.now() - timedelta(minutes=30)
                if state.updated_at > stale_limit:
                    return 0
            except Exception:
                pass

        state.status = "loading"
        state.processed = 0
        state.total = days
        state.percent = 0
        state.save(update_fields=["status", "processed", "total", "percent", "updated_at"])
        records = 0
        api = TabuaMareService()

        for offset in range(days):
            target_date = start + timedelta(days=offset)
            payload = api.get_tabua_mare(target_date)
            try:
                records += self._save_payload(payload, target_date)
            except Exception:
                state.status = "error"
                state.save(update_fields=["status", "updated_at"])
                return 0
            processed = offset + 1
            state.processed = processed
            state.percent = int(processed * 100 / days)
            state.save(update_fields=["processed", "percent", "updated_at"])

        state.status = "synced" if records else "error"
        state.save(update_fields=["status", "updated_at"])
        if records:
            cache.set(f"tabua-mare-synced:{start.isoformat()}", True, timeout=23 * 60 * 60)
        return records

    def ensure_up_to_date(self, start: Optional[date] = None, days: int = DEFAULT_DAYS) -> int:
        """Sincroniza a tábua uma vez por dia e na primeira carga com dados vazios."""
        start = start or timezone.localdate()
        today_key = start.isoformat()
        cache_key = f"tabua-mare-synced:{today_key}"

        if cache.get(cache_key):
            return 0

        records = 0
        api = TabuaMareService()
        for offset in range(days):
            target_date = start + timedelta(days=offset)
            payload = api.get_tabua_mare(target_date)
            records += self._save_payload(payload, target_date)

        if records:
            cache.set(cache_key, True, timeout=23 * 60 * 60)
        return records

    def _save_payload(self, payload: dict, target_date: date) -> int:
        if not isinstance(payload, dict) or "data" not in payload:
            return 0

        records = 0
        harbor = payload.get("data", [{}])[0]
        mean_level = float(harbor.get("mean_level", 1.34))

        for month in harbor.get("months", []):
            for day in month.get("days", []):
                if day.get("day") != target_date.day:
                    continue
                for hour in day.get("hours", []):
                    try:
                        event_time = datetime.strptime(hour["hour"], "%H:%M:%S").time()
                        level = float(hour["level"])
                    except (KeyError, TypeError, ValueError):
                        continue

                    kind = TideEntry.Kind.LOW if level < mean_level else TideEntry.Kind.HIGH
                    TideEntry.objects.update_or_create(
                        date=target_date,
                        time=event_time,
                        location="Porto de Cabedelo (PB)",
                        defaults={"height_m": level, "kind": kind},
                    )
                    records += 1
        return records

    def get_upcoming_by_day(self, start: Optional[date] = None, days: int = DEFAULT_DAYS) -> "OrderedDict[date, list]":
        """Retorna {data: [registros...]} dos próximos `days` dias."""
        start = start or timezone.localdate()
        entries = self.repository.list_between(start, start + timedelta(days=days - 1))
        grouped: OrderedDict = OrderedDict()
        for entry in entries:
            grouped.setdefault(entry.date, []).append(entry)
        return grouped
