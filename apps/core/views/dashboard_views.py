from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.db import transaction
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from apps.core.forms import (
    ComboDayFormSet,
    ComboManagementForm,
    PartnerManagementForm,
    PostForm,
    ReviewManagementForm,
    TourManagementForm,
    TourPhotoFormSet,
    WhatsAppSettingsForm,
)
from apps.core.models import Partner, Post, SiteSettings
from apps.reviews.models import Review
from apps.tours.models import Combo, Tour


class StaffAuthenticationForm(AuthenticationForm):
    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if not user.is_staff:
            from django.core.exceptions import ValidationError

            raise ValidationError("Esta conta não tem acesso ao painel.", code="not_staff")


class DashboardLoginView(LoginView):
    template_name = "dashboard/login.html"
    authentication_form = StaffAuthenticationForm
    redirect_authenticated_user = True
    next_page = reverse_lazy("core:dashboard")


class DashboardLogoutView(LogoutView):
    next_page = reverse_lazy("core:dashboard_login")


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    login_url = reverse_lazy("core:dashboard_login")

    def test_func(self):
        return self.request.user.is_staff


class DashboardHomeView(StaffRequiredMixin, TemplateView):
    template_name = "dashboard/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "tour_count": Tour.objects.filter(is_active=True).count(),
            "combo_count": Combo.objects.filter(is_active=True).count(),
            "post_count": Post.objects.filter(status=Post.Status.PUBLISHED).count(),
        })
        return context


class DashboardHelpView(StaffRequiredMixin, TemplateView):
    template_name = "dashboard/help.html"


class WhatsAppSettingsView(StaffRequiredMixin, UpdateView):
    model = SiteSettings
    form_class = WhatsAppSettingsForm
    template_name = "dashboard/whatsapp_settings_form.html"
    success_url = reverse_lazy("core:dashboard_whatsapp")

    def get_object(self, queryset=None):
        return SiteSettings.objects.get_or_create(pk=1)[0]

    def form_valid(self, form):
        messages.success(self.request, "Configurações do site salvas com sucesso.")
        return super().form_valid(form)


class TourListView(StaffRequiredMixin, ListView):
    model = Tour
    template_name = "dashboard/tour_list.html"
    context_object_name = "tours"


class TourFormMixin:
    model = Tour
    form_class = TourManagementForm
    template_name = "dashboard/tour_form.html"
    success_url = reverse_lazy("core:manage_tours")

    def get_photo_formset(self):
        if not hasattr(self, "_photo_formset"):
            instance = getattr(self, "object", None) or Tour()
            if self.request.method == "POST":
                self._photo_formset = TourPhotoFormSet(
                    self.request.POST,
                    self.request.FILES,
                    instance=instance,
                    prefix="photos",
                )
            else:
                self._photo_formset = TourPhotoFormSet(instance=instance, prefix="photos")
        return self._photo_formset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["photo_formset"] = self.get_photo_formset()
        return context

    def form_valid(self, form):
        photo_formset = self.get_photo_formset()
        if not photo_formset.is_valid():
            return self.form_invalid(form)
        with transaction.atomic():
            self.object = form.save()
            photo_formset.instance = self.object
            photo_formset.save()
        messages.success(self.request, "Passeio salvo com sucesso.")
        return redirect(self.get_success_url())


class TourCreateView(StaffRequiredMixin, TourFormMixin, CreateView):
    pass


class TourUpdateView(StaffRequiredMixin, TourFormMixin, UpdateView):
    pass


class ComboListView(StaffRequiredMixin, ListView):
    model = Combo
    template_name = "dashboard/combo_list.html"
    context_object_name = "combos"


class ComboFormMixin:
    model = Combo
    form_class = ComboManagementForm
    template_name = "dashboard/combo_form.html"
    success_url = reverse_lazy("core:manage_combos")

    def get_formset(self):
        if not hasattr(self, "_day_formset"):
            instance = getattr(self, "object", None) or Combo()
            if self.request.method == "POST":
                self._day_formset = ComboDayFormSet(self.request.POST, self.request.FILES, instance=instance)
            else:
                self._day_formset = ComboDayFormSet(instance=instance)
        return self._day_formset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["day_formset"] = self.get_formset()
        return context

    def form_valid(self, form):
        day_formset = self.get_formset()
        if not day_formset.is_valid():
            return self.form_invalid(form)
        with transaction.atomic():
            self.object = form.save()
            day_formset.instance = self.object
            day_formset.save()
        messages.success(self.request, "Pacote salvo com sucesso.")
        return redirect(self.get_success_url())


class ComboCreateView(StaffRequiredMixin, ComboFormMixin, CreateView):
    pass


class ComboUpdateView(StaffRequiredMixin, ComboFormMixin, UpdateView):
    pass


class ComboDeleteView(StaffRequiredMixin, DeleteView):
    model = Combo
    template_name = "dashboard/confirm_delete.html"
    success_url = reverse_lazy("core:manage_combos")

    def form_valid(self, form):
        messages.success(self.request, "Pacote removido.")
        return super().form_valid(form)


class PostListView(StaffRequiredMixin, ListView):
    model = Post
    template_name = "dashboard/post_list.html"
    context_object_name = "posts"


class PostFormMixin:
    model = Post
    form_class = PostForm
    template_name = "dashboard/post_form.html"
    success_url = reverse_lazy("core:manage_posts")

    def form_valid(self, form):
        messages.success(self.request, "Postagem salva com sucesso.")
        return super().form_valid(form)


class PostCreateView(StaffRequiredMixin, PostFormMixin, CreateView):
    pass


class PostUpdateView(StaffRequiredMixin, PostFormMixin, UpdateView):
    pass


class ReviewListView(StaffRequiredMixin, ListView):
    model = Review
    template_name = "dashboard/review_list.html"
    context_object_name = "reviews"


class ReviewUpdateView(StaffRequiredMixin, UpdateView):
    model = Review
    form_class = ReviewManagementForm
    template_name = "dashboard/review_form.html"
    success_url = reverse_lazy("core:manage_reviews")

    def form_valid(self, form):
        messages.success(self.request, "Avaliação atualizada com sucesso.")
        return super().form_valid(form)


class PartnerListView(StaffRequiredMixin, ListView):
    model = Partner
    template_name = "dashboard/partner_list.html"
    context_object_name = "partners"


class PartnerFormMixin:
    model = Partner
    form_class = PartnerManagementForm
    template_name = "dashboard/partner_form.html"
    success_url = reverse_lazy("core:manage_partners")

    def form_valid(self, form):
        messages.success(self.request, "Parceiro salvo com sucesso.")
        return super().form_valid(form)


class PartnerCreateView(StaffRequiredMixin, PartnerFormMixin, CreateView):
    pass


class PartnerUpdateView(StaffRequiredMixin, PartnerFormMixin, UpdateView):
    pass


class PostDeleteView(StaffRequiredMixin, DeleteView):
    model = Post
    template_name = "dashboard/confirm_delete.html"
    success_url = reverse_lazy("core:manage_posts")

    def form_valid(self, form):
        messages.success(self.request, "Postagem removida.")
        return super().form_valid(form)