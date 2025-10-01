from rest_framework import serializers
from .models import CustomUser

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "place_of_birth",
            "date_of_birth",
            "address",
            "tax_code",
            "document_pdf",
            "terms_accepted",
            "is_approved",  # lo leggiamo, ma di default resta False finché l'admin non approva
        ]
        read_only_fields = ["is_approved"]  # utente non lo modifica da sé
