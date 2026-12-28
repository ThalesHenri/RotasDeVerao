from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("painel/entrar/", views.DashboardLoginView.as_view(), name="dashboard_login"),
    path("painel/sair/", views.DashboardLogoutView.as_view(), name="dashboard_logout"),
    path("painel/ajuda/", views.DashboardHelpView.as_view(), name="dashboard_help"),
    path("painel/configuracoes/whatsapp/", views.WhatsAppSettingsView.as_view(), name="dashboard_whatsapp"),
    path("painel/", views.DashboardHomeView.as_view(), name="dashboard"),
    path("painel/passeios/", views.TourListView.as_view(), name="manage_tours"),
    path("painel/passeios/novo/", views.TourCreateView.as_view(), name="create_tour"),
    path("painel/passeios/<int:pk>/editar/", views.TourUpdateView.as_view(), name="edit_tour"),
    path("painel/pacotes/", views.ComboListView.as_view(), name="manage_combos"),
    path("painel/pacotes/novo/", views.ComboCreateView.as_view(), name="create_combo"),
    path("painel/pacotes/<int:pk>/editar/", views.ComboUpdateView.as_view(), name="edit_combo"),
    path("painel/pacotes/<int:pk>/excluir/", views.ComboDeleteView.as_view(), name="delete_combo"),
    path("painel/postagens/", views.PostListView.as_view(), name="manage_posts"),
    path("painel/postagens/nova/", views.PostCreateView.as_view(), name="create_post"),
    path("painel/postagens/<int:pk>/editar/", views.PostUpdateView.as_view(), name="edit_post"),
    path("painel/postagens/<int:pk>/excluir/", views.PostDeleteView.as_view(), name="delete_post"),
    path("painel/avaliacoes/", views.ReviewListView.as_view(), name="manage_reviews"),
    path("painel/avaliacoes/<int:pk>/editar/", views.ReviewUpdateView.as_view(), name="edit_review"),
    path("painel/parceiros/", views.PartnerListView.as_view(), name="manage_partners"),
    path("painel/parceiros/novo/", views.PartnerCreateView.as_view(), name="create_partner"),
    path("painel/parceiros/<int:pk>/editar/", views.PartnerUpdateView.as_view(), name="edit_partner"),
    path("dicas/<slug:slug>/", views.PostDetailView.as_view(), name="post_detail"),
    path("", views.HomeView.as_view(), name="home"),
    path("quem-somos/", views.AboutView.as_view(), name="about"),
    path("dicas/", views.TravelGuideView.as_view(), name="guide"),
    path("politica-de-privacidade/", views.PrivacyPolicyView.as_view(), name="privacy"),
    path("termos-de-uso/", views.TermsOfUseView.as_view(), name="terms"),
]
