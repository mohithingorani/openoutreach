from django.db import migrations


def enable_follow_ups(apps, schema_editor):
    Campaign = apps.get_model("linkedin", "Campaign")
    Campaign.objects.all().update(follow_up_enabled=True)


class Migration(migrations.Migration):

    dependencies = [
        ("linkedin", "0009_campaign_follow_up_enabled"),
    ]

    operations = [
        migrations.RunPython(enable_follow_ups, reverse_code=migrations.RunPython.noop),
    ]
