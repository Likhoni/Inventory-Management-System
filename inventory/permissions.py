from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAuthorizedEditor(BasePermission):
    """
    Authenticated users can read.
    Only staff/superusers can modify products.
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in SAFE_METHODS:
            return True

        return request.user.is_staff or request.user.is_superuser


class IsInvoiceAuthorized(BasePermission):
    """
    Authenticated users can view and create invoices.
    Only staff/superusers can update or delete invoices.
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in SAFE_METHODS or request.method == "POST":
            return True

        return request.user.is_staff or request.user.is_superuser
