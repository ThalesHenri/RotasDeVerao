from decimal import Decimal
from urllib.parse import quote

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.core.models import Post, SiteSettings
from apps.core.services import WhatsAppService
from apps.reviews.models import Review
from apps.tours.models import Combo, ComboDay, Tour


class DashboardTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.staff = user_model.objects.create_user(username="gerente", password="senha-segura", is_staff=True)
        self.customer = user_model.objects.create_user(username="visitante", password="senha-segura")

    def test_dashboard_requires_login_and_staff_access(self):
        response = self.client.get(reverse("core:dashboard"))
        self.assertRedirects(response, f"{reverse('core:dashboard_login')}?next={reverse('core:dashboard')}")

        self.client.force_login(self.customer)
        self.assertEqual(self.client.get(reverse("core:dashboard")).status_code, 403)

        self.client.force_login(self.staff)
        self.assertEqual(self.client.get(reverse("core:dashboard")).status_code, 200)

    def test_dashboard_help_requires_staff_and_shows_guidance(self):
        help_url = reverse("core:dashboard_help")
        response = self.client.get(help_url)
        self.assertRedirects(response, f"{reverse('core:dashboard_login')}?next={help_url}")

        self.client.force_login(self.customer)
        self.assertEqual(self.client.get(help_url).status_code, 403)

        self.client.force_login(self.staff)
        dashboard_response = self.client.get(reverse("core:dashboard"))
        self.assertContains(dashboard_response, reverse("core:dashboard_help"))
        self.assertContains(dashboard_response, "Ajuda do painel")

        response = self.client.get(help_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Passeios e preços")
        self.assertContains(response, reverse("core:manage_posts"))

    def test_staff_can_update_whatsapp_default_message(self):
        settings_url = reverse("core:dashboard_whatsapp")

        response = self.client.get(settings_url)
        self.assertRedirects(response, f"{reverse('core:dashboard_login')}?next={settings_url}")

        self.client.force_login(self.customer)
        self.assertEqual(self.client.get(settings_url).status_code, 403)

        self.client.force_login(self.staff)
        response = self.client.get(settings_url)
        self.assertEqual(response.status_code, 200)

        response = self.client.post(settings_url, {
            "whatsapp_number": "5583996465297",
            "whatsapp_display": "(83) 99646-5297",
            "whatsapp_default_message": "Olá! Quero reservar um passeio pela Paraíba.",
        })
        self.assertRedirects(response, settings_url)

        settings = SiteSettings.objects.get(pk=1)
        self.assertEqual(settings.whatsapp_default_message, "Olá! Quero reservar um passeio pela Paraíba.")
        self.assertIn(quote(settings.whatsapp_default_message), WhatsAppService().build_link())

    def test_staff_can_create_tour_with_price(self):
        self.client.force_login(self.staff)
        response = self.client.post(reverse("core:create_tour"), {
            "name": "Piscinas do Seixas",
            "city": "João Pessoa",
            "modality": "shared",
            "short_description": "Passeio às piscinas naturais",
            "price_cash": "125.00",
            "is_active": "on",
        })

        self.assertRedirects(response, reverse("core:manage_tours"))
        tour = Tour.objects.get(slug="piscinas-do-seixas")
        self.assertEqual(tour.price_cash, Decimal("125.00"))
        self.assertTrue(tour.is_active)

    def test_staff_can_create_combo_with_day(self):
        self.client.force_login(self.staff)
        response = self.client.post(reverse("core:create_combo"), {
            "name": "Fim de semana",
            "days_count": "1",
            "price_individual": "500.00",
            "description": "Pacote de exemplo",
            "is_active": "on",
            "days-TOTAL_FORMS": "1",
            "days-INITIAL_FORMS": "0",
            "days-MIN_NUM_FORMS": "0",
            "days-MAX_NUM_FORMS": "1000",
            "days-0-day_number": "1",
            "days-0-title": "Litoral sul",
            "days-0-tour": "",
        })

        self.assertRedirects(response, reverse("core:manage_combos"))
        combo = Combo.objects.get(slug="fim-de-semana")
        self.assertEqual(combo.price_individual, Decimal("500.00"))
        self.assertTrue(ComboDay.objects.filter(combo=combo, day_number=1, title="Litoral sul").exists())

    def test_staff_can_update_review_and_non_staff_cannot_access_review_dashboard(self):
        review = Review.objects.create(
            author_name="Ana Lima",
            rating=3,
            text="Experiência boa.",
            source=Review.Source.GOOGLE,
        )
        list_url = reverse("core:manage_reviews")
        edit_url = reverse("core:edit_review", args=[review.pk])

        self.client.force_login(self.customer)
        self.assertEqual(self.client.get(list_url).status_code, 403)
        self.assertEqual(self.client.get(edit_url).status_code, 403)

        self.client.force_login(self.staff)
        response = self.client.get(list_url)
        self.assertContains(response, "Ana Lima")
        self.assertContains(response, edit_url)
        self.assertEqual(self.client.get(edit_url).status_code, 200)

        response = self.client.post(edit_url, {
            "author_name": "Ana L.",
            "rating": "5",
            "text": "Atendimento excelente e passeio inesquecível.",
            "source": Review.Source.INSTAGRAM,
            "reviewed_at": "2026-12-20",
            "is_published": "on",
        })

        self.assertRedirects(response, list_url)
        review.refresh_from_db()
        self.assertEqual(review.author_name, "Ana L.")
        self.assertEqual(review.rating, 5)
        self.assertEqual(review.source, Review.Source.INSTAGRAM)
        self.assertTrue(review.is_published)

    def test_published_post_is_public_but_draft_is_not(self):
        self.client.force_login(self.staff)
        response = self.client.post(reverse("core:create_post"), {
            "title": "Dica de viagem",
            "summary": "Uma dica para aproveitar melhor a viagem.",
            "body": "Confira a tábua da maré antes de sair.",
            "status": Post.Status.PUBLISHED,
        })

        self.assertRedirects(response, reverse("core:manage_posts"))
        post = Post.objects.get(slug="dica-de-viagem")
        self.assertContains(self.client.get(reverse("core:guide")), post.title)
        self.assertContains(self.client.get(post.get_absolute_url()), post.body)

        post.status = Post.Status.DRAFT
        post.save()
        self.assertNotContains(self.client.get(reverse("core:guide")), post.title)
        self.assertEqual(self.client.get(post.get_absolute_url()).status_code, 404)