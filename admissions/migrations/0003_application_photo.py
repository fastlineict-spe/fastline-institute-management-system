from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ("admissions", "0002_application_reference_number"),
    ]

    operations = [
        migrations.AddField(
            model_name="application",
            name="photo",
            field=models.ImageField(
                upload_to="admission_photos/",
                blank=True,
                null=True,
            ),
        ),
    ]
