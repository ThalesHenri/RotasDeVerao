from django.urls import path

from . import views

app_name = "tours"

urlpatterns = [
    path("passeios/", views.TourListView.as_view(), name="tour_list"),
    path("passeios/<slug:slug>/", views.TourDetailView.as_view(), name="tour_detail"),
    path("experiencias-privativas/", views.PrivateExperiencesView.as_view(), name="private_list"),
    path("combos/", views.ComboListView.as_view(), name="combo_list"),
    path("combos/<slug:slug>/", views.ComboDetailView.as_view(), name="combo_detail"),
    path("categorias/<slug:slug>/", views.CategoryDetailView.as_view(), name="category_detail"),
]
