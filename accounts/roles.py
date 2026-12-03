"""Role helpers shared by every app.

Roles live on User.role. Each role also has a matching Django group
(created by the setup_roles command) so permissions can be managed in
the admin, as required by FR-108.
"""

from functools import wraps

from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied

from .models import User

# Maps each role to the group created by setup_roles.
ROLE_GROUPS = {
    User.Role.CUSTOMER: "Customer",
    User.Role.BARBER: "Barber",
    User.Role.OWNER: "Owner",
}


def sync_role_group(user):
    """Put the user in the group for their role and out of the others."""

    wanted = ROLE_GROUPS.get(user.role)
    other_groups = [name for name in ROLE_GROUPS.values() if name != wanted]
    user.groups.remove(*Group.objects.filter(name__in=other_groups))

    if wanted:
        group, _ = Group.objects.get_or_create(name=wanted)
        user.groups.add(group)


def role_required(*roles):
    """Allow a view only for logged in users with one of the given roles.

    Anonymous users are sent to the login page. Logged in users with the
    wrong role get a 403 page.
    """

    def decorator(view):
        @wraps(view)
        @login_required
        def wrapper(request, *args, **kwargs):
            if request.user.role not in roles:
                raise PermissionDenied
            return view(request, *args, **kwargs)

        return wrapper

    return decorator
