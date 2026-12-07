from django_extension.models import ExtendedEnum


class Accessibility(ExtendedEnum):
    """Accessibility level of the data. Multiple choices are offered : open access, upon request, confidential."""

    CONFIDENTIAL = ("C", "Confidential")
    REQUEST = ("R", "Upon request")
    OPEN = ("O", "Open access")
