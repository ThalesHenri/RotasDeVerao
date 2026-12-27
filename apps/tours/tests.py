"""Testes da camada de service de passeios (rode com: python manage.py test)."""
from decimal import Decimal

from django.http import Http404
from django.test import TestCase

from apps.tours.models import Tour
from apps.tours.services import TourService


class TourServiceTests(TestCase):
    def setUp(self):
        self.shared = Tour.objects.create(name="Seixas", slug="seixas", city="João Pessoa",
                                          short_description="x", price_cash=Decimal("100"))
        self.private = Tour.objects.create(name="Buggy", slug="buggy", city="Conde", modality="private",
                                           short_description="y", price_cash=Decimal("650"))
        Tour.objects.create(name="Inativo", slug="inativo", city="Conde", short_description="z", is_active=False)
        self.service = TourService()

    def test_filter_by_modality(self):
        self.assertEqual(list(self.service.filter_catalog(modality="private")), [self.private])

    def test_invalid_modality_is_ignored(self):
        self.assertEqual(self.service.filter_catalog(modality="xpto").count(), 2)

    def test_inactive_tours_are_hidden(self):
        with self.assertRaises(Http404):
            self.service.get_by_slug_or_404("inativo")

    def test_detail_context_has_whatsapp_link(self):
        ctx = self.service.get_detail_context("seixas")
        self.assertTrue(ctx["booking_link"].startswith("https://wa.me/"))
