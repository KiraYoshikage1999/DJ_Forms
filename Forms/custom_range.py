from django import template

register = template.Library()

@register.filter(name='django_range')
def django_range(start_value, end_value):
    try:
        
        return range(int(start_value), int(end_value))
    except (ValueError, TypeError):
        
        return []