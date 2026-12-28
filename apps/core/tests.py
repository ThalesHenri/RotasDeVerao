from io import BytesIO
from decimal import Decimal
from tempfile import TemporaryDirectory
from urllib.parse import quote

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.test import override_settings
from django.urls import reverse
from PIL import Image

from apps.core.models import Partner, Post, SiteSettings
from apps.core.services import WhatsAppService
from apps.reviews.models import Review
from apps.tours.models import Combo, ComboDay, Tour, TourPhoto


def make_test_image(name="test.png"):
    image = Image.new("RGB", (2, 2), color="red")
    content = BytesIO()
    image.save(content, format="PNG")
    return SimpleUploadedFile(name, content.getvalue(), content_type="image/png")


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
            "tagline": "Jampa te espera",
            "banner_text": "BORA PRA JAMPA!",
            "about_title": "Nossa história",
            "about_subtitle": "A Paraíba é nosso destino.",
            "about_text": "Somos uma agência local especializada em experiências pela Paraíba.",
            "whatsapp_number": "5583996465297",
            "whatsapp_display": "(83) 99646-5297",
            "whatsapp_default_message": "Olá! Quero reservar um passeio pela Paraíba.",
            "instagram_handle": "@rotasdeverao",
            "certifications": "ABAV\nCadastur",
            "payment_methods": ["Pix", "Visa", "Mastercard"],
        })
        self.assertRedirects(response, settings_url)

        settings = SiteSettings.objects.get(pk=1)
        self.assertEqual(settings.tagline, "Jampa te espera")
        self.assertEqual(settings.banner_text, "BORA PRA JAMPA!")
        self.assertEqual(settings.about_title, "Nossa história")
        self.assertEqual(settings.about_text, "Somos uma agência local especializada em experiências pela Paraíba.")
        self.assertContains(self.client.get(reverse("core:home")), "BORA PRA JAMPA!")
        about_response = self.client.get(reverse("core:about"))
        self.assertContains(about_response, "Nossa história")
        self.assertContains(about_response, "Somos uma agência local especializada em experiências pela Paraíba.")
        self.assertEqual(settings.whatsapp_default_message, "Olá! Quero reservar um passeio pela Paraíba.")
        self.assertEqual(settings.instagram_handle, "rotasdeverao")
        self.assertEqual(settings.certifications_list, ["ABAV", "Cadastur"])
        self.assertEqual(settings.payment_methods_list, ["Pix", "Visa", "Mastercard"])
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
            "photos-TOTAL_FORMS": "1",
            "photos-INITIAL_FORMS": "0",
            "photos-MIN_NUM_FORMS": "0",
            "photos-MAX_NUM_FORMS": "1000",
            "photos-0-order": "0",
        })

        self.assertRedirects(response, reverse("core:manage_tours"))
        tour = Tour.objects.get(slug="piscinas-do-seixas")
        self.assertEqual(tour.price_cash, Decimal("125.00"))
        self.assertTrue(tour.is_active)

    def test_public_home_has_hero_carousel_and_extra_gallery_controls(self):
        response = self.client.get(reverse("core:home"))
        self.assertContains(response, 'data-hero-carousel')
        self.assertContains(response, 'HeroImg1.jpeg')
        self.assertContains(response, 'HeroImg4.jpeg')

    def test_staff_can_upload_extra_tour_photos(self):
        self.client.force_login(self.staff)
        form_response = self.client.get(reverse("core:create_tour"))
        self.assertEqual(form_response.status_code, 200)
        self.assertContains(form_response, "Galeria de fotos")

        data = {
            "name": "Passeio com galeria",
            "city": "João Pessoa",
            "modality": "shared",
            "short_description": "Passeio de teste com mais de uma foto",
            "is_active": "on",
            "photos-TOTAL_FORMS": "1",
            "photos-INITIAL_FORMS": "0",
            "photos-MIN_NUM_FORMS": "0",
            "photos-MAX_NUM_FORMS": "1000",
            "photos-0-caption": "Piscinas naturais",
            "photos-0-order": "1",
            "photos-0-image": make_test_image("piscinas.png"),
        }

        with TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):
            response = self.client.post(reverse("core:create_tour"), data)

            self.assertRedirects(response, reverse("core:manage_tours"))
            tour = Tour.objects.get(slug="passeio-com-galeria")
            photo = TourPhoto.objects.get(tour=tour)
            self.assertEqual(photo.caption, "Piscinas naturais")
            detail_response = self.client.get(tour.get_absolute_url())
            self.assertContains(detail_response, "Piscinas naturais")
            self.assertContains(detail_response, 'data-gallery-open')
            self.assertContains(detail_response, 'data-gallery-lightbox')
            self.assertContains(detail_response, 'data-lightbox-next')

    def test_staff_can_register_partner_and_public_home_shows_active_partner(self):
        self.client.force_login(self.staff)
        partner_url = reverse("core:create_partner")
        self.assertEqual(self.client.get(reverse("core:manage_partners")).status_code, 200)
        self.assertEqual(self.client.get(partner_url).status_code, 200)

        with TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):
            response = self.client.post(partner_url, {
                "name": "Parceiro local",
                "logo": make_test_image("parceiro.png"),
                "website_url": "https://example.com/",
                "is_active": "on",
                "order": "0",
            })

            self.assertRedirects(response, reverse("core:manage_partners"))
            partner = Partner.objects.get(name="Parceiro local")
            self.assertContains(self.client.get(reverse("core:home")), partner.name)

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

    def test_delete_confirmation_links_back_to_item_list(self):
        combo = Combo.objects.create(
            name="Pacote de teste",
            slug="pacote-de-teste",
            days_count=1,
            price_individual=Decimal("500.00"),
        )
        self.client.force_login(self.staff)

        response = self.client.get(reverse("core:delete_combo", args=[combo.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, f'href="{reverse("core:manage_combos")}"')
        self.assertNotContains(response, "javascript:history.back()")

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
        guide_response = self.client.get(reverse("core:guide"))
        home_response = self.client.get(reverse("core:home"))
        self.assertContains(guide_response, post.title)
        self.assertContains(home_response, "<h2 class=\"section__title\">Feed</h2>", html=True)
        self.assertContains(home_response, post.title)
        self.assertContains(self.client.get(post.get_absolute_url()), post.body)

        post.status = Post.Status.DRAFT
        post.save()
        self.assertNotContains(self.client.get(reverse("core:guide")), post.title)
        self.assertEqual(self.client.get(post.get_absolute_url()).status_code, 404)