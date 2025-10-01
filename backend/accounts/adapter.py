# accounts/adapter.py
from allauth.account.adapter import DefaultAccountAdapter
import uuid
from django.shortcuts import redirect
from rest_framework_simplejwt.tokens import RefreshToken
import urllib.parse

class CustomAccountAdapter(DefaultAccountAdapter):


    def save_user(self, request, user, form, commit=True):
        user = super().save_user(request, user, form, commit=False)
        if not user.tax_code:
            user.tax_code = f"temp-{uuid.uuid4()}"
        if commit:
            user.save()
        return user


    def get_login_redirect_url(self, request):
        user = request.user

        print("USER TROVATO:", user)

        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)  # <-- usa questo
        refresh_token = str(refresh)              # <-- volendo puoi passare anche questo

        print("ACCESS TOKEN GENERATO:", access_token)
        print("REFRESH TOKEN GENERATO:", refresh_token)

        frontend_url = "http://localhost:3000/login-success"
        return f"{frontend_url}?access={urllib.parse.quote(access_token)}&refresh={urllib.parse.quote(refresh_token)}"


    def get_signup_redirect_url(self, request):
        print("🎯 ENTRATO IN get_signup_redirect_url!")
        user = request.user

        if not user.is_authenticated:
            return "/accounts/login/"
        
        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)
        refresh_token = str(refresh)
        frontend_url = "http://localhost:3000/login-success"

        if not user.is_complete:
            return f"http://localhost:3000/complete-profile?access={urllib.parse.quote(access_token)}&refresh={urllib.parse.quote(refresh_token)}"
        
        return f"{frontend_url}?access={urllib.parse.quote(access_token)}&refresh={urllib.parse.quote(refresh_token)}"


