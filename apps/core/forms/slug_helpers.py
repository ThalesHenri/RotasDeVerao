from django.utils.text import slugify


def unique_slug(model, value, instance_pk=None):
    base = slugify(value) or "conteudo"
    candidate = base
    suffix = 2
    records = model._default_manager.all()
    if instance_pk:
        records = records.exclude(pk=instance_pk)
    while records.filter(slug=candidate).exists():
        candidate = f"{base}-{suffix}"
        suffix += 1
    return candidate