"""Shared display order for service categories."""

CATEGORY_ORDER = ["Cuts & Shaves", "Kids & Specials", "Beard & Grooming", "Extras"]

# Price list order within each category.
SERVICE_ORDER = [
    "Fade", "Scissors Top", "Gents Full Head Scissor", "Buzz Cut", "Head Shave",
    "Hot Towel Shave",
    "Kids under 10yrs", "Kids under 10yrs Scissor Top", "Kids under 10yrs Full Scissors",
    "Students", "Pensioners",
    "Beard Shave with Clipper", "Beard Clean Up with Clipper", "Fiber Line Up (Trim)",
    "Wax Nose & Ears", "Threading", "Full Color",
    "Medi & Pedi (Combo)", "Medi", "Pedi",
]


def category_sort_key(category):
    """Known shop categories first, in menu order, then any others by name."""

    if category.name in CATEGORY_ORDER:
        return (0, CATEGORY_ORDER.index(category.name), category.name)
    return (1, 0, category.name)


def service_sort_key(service):
    if service.name in SERVICE_ORDER:
        return (0, SERVICE_ORDER.index(service.name), service.name)
    return (1, 0, service.name)
