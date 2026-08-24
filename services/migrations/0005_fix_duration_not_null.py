from django.db import migrations, models


def copy_duration_values(apps, schema_editor):
    """Copy existing service durations into the new required field."""

    Service = apps.get_model("services", "Service")

    for service in Service.objects.all():
        service.duration_minutes_required = service.duration_minutes
        service.save(
            update_fields=["duration_minutes_required"],
        )


class Migration(migrations.Migration):
    """Repair the duration column so it cannot contain NULL values."""

    dependencies = [
        ("services", "0004_make_duration_required"),
    ]

    operations = [
        migrations.AddField(
            model_name="service",
            name="duration_minutes_required",
            field=models.PositiveIntegerField(
                default=30,
            ),
        ),
        migrations.RunPython(
            copy_duration_values,
            migrations.RunPython.noop,
        ),
        migrations.RemoveField(
            model_name="service",
            name="duration_minutes",
        ),
        migrations.RenameField(
            model_name="service",
            old_name="duration_minutes_required",
            new_name="duration_minutes",
        ),
        migrations.AlterField(
            model_name="service",
            name="duration_minutes",
            field=models.PositiveIntegerField(),
        ),
    ]