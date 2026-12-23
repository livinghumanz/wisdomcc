"""Rename the preschool from "London Kids" to "Wisdom Kids" (client request, 2026-12-23).

Two sentences described a tie-up with "London Kids Preschool"; a straight rename
would have the school collaborating with itself, so those are reworded instead.
Email addresses and social-media URLs are real accounts and are left alone.
"""
from django.db import migrations

REWORD = [
    ('In collaboration with London Kids Preschool, we provide', 'At Wisdom Kids, we provide'),
    (' Wisdom Coaching Centre collaborates with the trusted London Kids Preschool program.', ''),
]


def rename(text):
    for old, new in REWORD:
        text = text.replace(old, new)
    return text.replace('London Kids', 'Wisdom Kids')


def apply(apps, schema_editor):
    Brand = apps.get_model('institutions', 'Brand')
    preschool = Brand.objects.filter(slug='preschool').first()
    if not preschool:
        return
    for field in ('name', 'short_name', 'welcome_heading', 'intro', 'about', 'admissions_note',
                  'tagline', 'descriptor', 'vision', 'mission'):
        setattr(preschool, field, rename(getattr(preschool, field)))
    preschool.save()

    for model, fields in (('Program', ('name', 'intro', 'focus_areas')),
                          ('BrandSection', ('title', 'intro', 'bullets', 'outro')),
                          ('Branch', ('name', 'address')),
                          ('TeamMember', ('role', 'bio'))):
        Model = apps.get_model('institutions', model)
        for obj in Model.objects.all():
            for field in fields:
                setattr(obj, field, rename(getattr(obj, field)))
            obj.save()


class Migration(migrations.Migration):

    dependencies = [('institutions', '0009_ui003_content_update')]

    operations = [migrations.RunPython(apply, migrations.RunPython.noop)]
