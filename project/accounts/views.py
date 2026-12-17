from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import User


def signin(request):
    if request.user.is_authenticated:
        return redirect("/")
    users = (
        User.objects.filter(
            demo=True, is_active=True, username__in=["student1", "student2", "staff1"]
        ).order_by("is_staff", "username")
        if settings.DEMO_MODE
        else []
    )
    form = AuthenticationForm(
        request, data=request.POST if request.method == "POST" else None
    )
    if users and request.POST.get("demo"):
        login(request, get_object_or_404(users, username=request.POST["demo"]))
    elif form.is_valid():
        login(request, form.get_user())
    else:
        return render(request, "login.html", dict(form=form, users=users))
    return redirect("/")


def error(request, exception=None, status=403, **kwargs):
    return render(request, "error.html", dict(status=status), status=status)
