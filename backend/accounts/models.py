from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.timezone import now
import os
from django.conf import settings

def user_directory_path(instance, filename):
    folder_name = f"{instance.first_name.lower()}_{instance.last_name.lower()}_{now().date()}"
    return f"users/{folder_name}/{filename}"

class CustomUser(AbstractUser):
    place_of_birth = models.CharField(max_length=255, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    tax_code = models.CharField(max_length=16, blank=True, null=True)  # codice fiscale
    document_pdf = models.FileField(upload_to=user_directory_path, blank=True, null=True)
    terms_accepted = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=False)  # approvazione admin
    is_complete = models.BooleanField(default=False)


    def save(self, *args, **kwargs):
        folder_name = f"{self.first_name.lower()}_{self.last_name.lower()}_{now().date()}"
        user_path = os.path.join(settings.MEDIA_ROOT, "users", folder_name)
        if not os.path.exists(user_path):
            os.makedirs(user_path)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({self.first_name} {self.last_name})"
