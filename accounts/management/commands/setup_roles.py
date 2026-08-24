from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    """Create the default SoSo The Barber user groups."""

    help = "Create the default Customer, Barber, and Owner groups."

    ROLE_GROUPS = (
        "Customer",
        "Barber",
        "Owner",
    )

    def handle(self, *args, **options):
        """Create each required group if it does not already exist."""

        for group_name in self.ROLE_GROUPS:
            group, created = Group.objects.get_or_create(
                name=group_name,
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Created group: {group_name}"
                    )
                )
            else:
                self.stdout.write(
                    f"Group already exists: {group_name}"
                )

        self.stdout.write(
            self.style.SUCCESS(
                "Role groups have been configured successfully."
            )
        )