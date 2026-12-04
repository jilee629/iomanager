from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("iomanager_app", "0011_systemsetting"),
    ]

    operations = [
        migrations.AddField(
            model_name="customer",
            name="note",
            field=models.TextField(blank=True, default="", verbose_name="기록"),
        ),
        migrations.AddField(
            model_name="customer",
            name="note_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
    ]
