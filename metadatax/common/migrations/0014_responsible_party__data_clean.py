from django.db import migrations


# noinspection pep8-naming,unused-parameter
def clean_external_ids(apps, schema_editor):
    ResponsibleParty = apps.get_model("common", "ResponsibleParty")
    ResponsibleParty.objects.update(external_id=None)


class Migration(migrations.Migration):
    dependencies = [
        ("common", "0013_responsible_party__data"),
    ]

    operations = [
        migrations.RunPython(clean_external_ids, migrations.RunPython.noop),
    ]
