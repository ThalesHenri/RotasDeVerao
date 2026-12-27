from django.db import migrations, models


OLD_NUMBER = "5583900000000"
OLD_DISPLAY = "(83) 9 0000-0000"
NEW_NUMBER = "5583996465297"
NEW_DISPLAY = "(83) 99646-5297"


def update_whatsapp(apps, schema_editor):
    site_settings = apps.get_model("core", "SiteSettings")
    settings = site_settings.objects.filter(pk=1).first()
    if not settings:
        return

    if settings.whatsapp_number == OLD_NUMBER:
        settings.whatsapp_number = NEW_NUMBER
    if settings.whatsapp_display == OLD_DISPLAY:
        settings.whatsapp_display = NEW_DISPLAY
    settings.save(update_fields=["whatsapp_number", "whatsapp_display"])


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0003_site_settings_brand_name"),
    ]

    operations = [
        migrations.AlterField(
            model_name="sitesettings",
            name="whatsapp_number",
            field=models.CharField(
                default="5583996465297",
                help_text="Ex.: 5583999999999 — usado para montar os links wa.me. PREENCHA com o número real.",
                max_length=20,
                verbose_name="WhatsApp (só dígitos, com DDI)",
            ),
        ),
        migrations.AlterField(
            model_name="sitesettings",
            name="whatsapp_display",
            field=models.CharField(default="(83) 99646-5297", max_length=30, verbose_name="WhatsApp (exibição)"),
        ),
        migrations.RunPython(update_whatsapp, migrations.RunPython.noop),
    ]
