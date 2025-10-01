from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser

    # campi visibili nella lista utenti
    list_display = ("username", "email", "first_name", "last_name", "is_staff", "is_approved", "is_complete")

    # campo approved modificabile direttamente dalla lista utenti
    list_editable = ("is_approved",)

    # filtri a destra
    list_filter = ("is_staff", "is_superuser", "is_approved")

    # barra di ricerca
    search_fields = ("username", "email", "first_name", "last_name", "tax_code")

    ordering = ("email",)

    # campi mostrati quando apri un utente
    fieldsets = UserAdmin.fieldsets + (
        ("Extra info", {
            "fields": (
                "place_of_birth", "date_of_birth", "address", "tax_code",
                "document_pdf", "terms_accepted", "is_approved", "is_complete"
            )
        }),
    )


