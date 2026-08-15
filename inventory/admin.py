from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, CustomerCategory, Customer, Product, Invoice, InvoiceItem

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    ordering = ("email",)
    list_display = ("email", "first_name", "last_name", "is_staff", "is_active")
    fieldsets = UserAdmin.fieldsets + (
        ("Profile", {"fields": ("phone", "address")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "password1", "password2", "first_name", "last_name", "phone", "address", "is_staff", "is_active"),
        }),
    )
    search_fields = ("email", "first_name", "last_name")

admin.site.register(CustomerCategory)
admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Invoice)
admin.site.register(InvoiceItem)
