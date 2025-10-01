from django.shortcuts import redirect
from django.contrib import messages

def approved_user_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")
        if not request.user.is_approved:
            messages.error(request, "Il tuo account deve essere approvato da un amministratore.")
            return redirect("home")
        return view_func(request, *args, **kwargs)
    return wrapper
