from django.urls import include, path
from .views import me, register_api, complete_profile, test_api
from . import views

urlpatterns = [
    path("approve-user/<int:user_id>/", views.approve_user, name="approve_user"),
    path("redirect-after-login/", views.redirect_after_login, name="redirect_after_login"),
    path("test/", test_api),
    path("register/", register_api),
    path("complete-profile/", complete_profile, name="complete_profile"),
    path("me/", me),
]
