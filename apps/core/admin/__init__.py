# O autodiscover do Django importa `apps.core.admin`; os imports abaixo
# registram cada ModelAdmin, que vive no seu próprio arquivo.
from .site_settings_admin import SiteSettingsAdmin  # noqa: F401
