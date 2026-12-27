"""
Roteamento principal. Cada app expõe o próprio urls.py, mantendo as rotas
próximas do domínio que atendem. Os caminhos espelham os do site original
(/passeios/, /combos/, /tabua-da-mare/ ...).
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.core.urls")),
    # contact vem ANTES de tours: "/passeios/roteiro-personalizado/" precisa casar
    # aqui antes de cair no padrão genérico "/passeios/<slug>/" da app tours.
    path("", include("apps.contact.urls")),
    path("", include("apps.tours.urls")),
    path("avaliacoes/", include("apps.reviews.urls")),
    path("tabua-da-mare/", include("apps.tides.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
