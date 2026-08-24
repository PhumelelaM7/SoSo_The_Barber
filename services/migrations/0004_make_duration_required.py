from django.db import migrations, models


class Migration(migrations.Migration):
    """Make service duration required."""

    dependencies = [
        ("services", "0003_service_duration_minutes"),
    ]
    # 
    operations = [
        migrations.AlterField(
            model_name="service",
            name="duration_minutes",
            field=models.PositiveIntegerField(),
        ),
    ]