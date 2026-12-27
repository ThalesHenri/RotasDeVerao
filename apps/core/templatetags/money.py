"""Filtro para exibir valores no padrão brasileiro: 1234.5 -> R$ 1.234,50."""
from decimal import Decimal

from django import template

register = template.Library()


@register.filter
def brl(value) -> str:
    if value in (None, ""):
        return ""
    value = Decimal(value)
    inteiro, centavos = f"{value:,.2f}".split(".")
    inteiro = inteiro.replace(",", ".")
    # Valores redondos aparecem sem centavos (R$ 100), como no site original.
    return f"R$ {inteiro}" if centavos == "00" else f"R$ {inteiro},{centavos}"
