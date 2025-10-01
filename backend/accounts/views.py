from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import CustomUser
from django.views.decorators.http import require_POST
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import CustomUser
from .serializers import UserSerializer
from rest_framework.decorators import api_view, parser_classes, permission_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated
from django.views.decorators.csrf import csrf_exempt
from .permissions import IsProfileComplete
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import AccessToken

import logging
logger = logging.getLogger(__name__)

User = get_user_model()


@api_view(["GET"])
@permission_classes([IsProfileComplete])
def my_protected_api(request):
    return Response({"data": "solo per utenti completi!"})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me(request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser])
def register_api(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@require_POST
@login_required
def approve_user(request, user_id):
    if not request.user.is_staff:
        return redirect("dashboard")

    user_to_approve = CustomUser.objects.get(id=user_id)
    user_to_approve.is_approved = True
    user_to_approve.save()

    return redirect("admin_dashboard")


@login_required
def redirect_after_login(request):
    if request.user.is_staff:   # 👈 admin o staff
        return redirect("admin_dashboard")
    return redirect("dashboard")  # 👈 utente normale


@api_view(["GET"])
def test_api(request):
    return Response({"message": "API attiva!"})


@csrf_exempt
@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser])
def complete_profile(request):
    print(">>> Entrato in complete_profile con utente:", request.user)
    logger.info("Entrato in complete_profile con utente: %s", request.user)
    logger.debug("Payload: %s", request.data)
    # 1) Leggi header Authorization
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return Response({"error": "Missing Bearer token"}, status=401)

    raw_token = auth.split(" ", 1)[1].strip()
    print("=== AUTH HEADER RICEVUTO ===", auth[:80] + "...")

    # 2) Decodifica manualmente l'access token
    try:
        token = AccessToken(raw_token)
        print("🎯 TOKEN PAYLOAD:", token.payload)
        user_id = token.get("user_id")
        print("🎯 user_id dal token:", user_id)
    except Exception as e:
        return Response({"error": "Invalid token", "detail": str(e)}, status=401)

    # 3) Carica l'utente e aggiorna i dati
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    serializer = UserSerializer(user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save(is_complete=True)
        return Response(
            {"message": "Profilo completato!", "user": serializer.data},
            status=status.HTTP_200_OK
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
