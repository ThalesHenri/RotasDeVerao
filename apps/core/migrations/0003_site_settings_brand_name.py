from django.db import migrations, models


def update_default_brand_name(apps, schema_editor):
    site_settings = apps.get_model("core", "SiteSettings")
    site_settings.objects.filter(company_name__in=["rotasdeverao", "Rotas em Jampa"]).update(
        company_name="Rotas de Verão"
    )


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0002_post"),
    ]

    operations = [
        migrations.AlterField(
            model_name="sitesettings",
            name="company_name",
            field=models.CharField(default="Rotas de Verão", max_length=120, verbose_name="nome da empresa"),
        ),
        migrations.RunPython(update_default_brand_name, migrations.RunPython.noop),
    ]