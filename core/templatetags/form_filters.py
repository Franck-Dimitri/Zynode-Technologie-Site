from django import template # type: ignore

register = template.Library()

@register.filter(name='add_class')
def add_class(field, css):
    return field.as_widget(attrs={"class": css})

@register.filter(name='add_attr')
def add_attr(field, attr):
    attr_name, attr_value = attr.split(',')
    return field.as_widget(attrs={attr_name: attr_value})
