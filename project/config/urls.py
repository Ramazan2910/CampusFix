from django.urls import path
from django.contrib.auth.views import LogoutView
from accounts.views import signin, error
from campus.views import home, floor
from issues import views as v
from dashboard.views import listing, index
from functools import partial

urlpatterns = [
    path("", index),
    path("login/", signin),
    path("logout/", LogoutView.as_view()),
    path("campus/", home, name="home"),
    path("floor/", floor, name="floor"),
    path("new/", v.create),
    path("check/", v.check),
    path("issue/<int:pk>/", v.detail, name="detail"),
    path("issue/<int:pk>/confirm/", v.confirm),
    path("issue/<int:pk>/status/", v.change),
] + [path(f"{n}/", listing, name=n) for n in ("dashboard", "mine", "all", "resolved")]
handler400 = partial(error, status=400)
handler403 = error
handler404 = partial(error, status=404)
handler500 = partial(error, status=500)

# Local demo uses Django's error pages and serves only bundled assets on loopback.
from django.conf import settings
from django.views.static import serve

if settings.DEMO_MODE and not settings.DEBUG:
    urlpatterns.append(
        path("static/<path:path>", serve, {"document_root": settings.BASE_DIR / "static"})
    )
