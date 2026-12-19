from django import template
from decimal import Decimal

register = template.Library()

@register.filter
def discount_percentage(selling_price, discounted_price):
    if not selling_price or not discounted_price:
        return 0
    try:
        selling_price = float(selling_price)
        discounted_price = float(discounted_price)
        if selling_price <= 0:
            return 0
        discount = selling_price - discounted_price
        percentage = (discount / selling_price) * 100
        return int(percentage)
    except (ValueError, TypeError):
        return 0