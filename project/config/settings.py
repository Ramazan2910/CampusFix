import os
from pathlib import Path
from dotenv import load_dotenv
from django.core.management.utils import get_random_secret_key

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
DEBUG = os.getenv("DEBUG") == "1"
DEMO_MODE = os.getenv("DEMO_MODE") == "1"
SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    key = BASE_DIR / ".localkey"
    if not key.exists():
        key.write_text(get_random_secret_key())
    SECRET_KEY = key.read_text()
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
INSTALLED_APPS = [
    "django.contrib." + x
    for x in ["auth", "contenttypes", "sessions", "messages", "staticfiles"]
] + ["accounts", "campus", "issues", "dashboard"]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [
    dict(
        BACKEND="django.template.backends.django.DjangoTemplates",
        DIRS=[BASE_DIR / "templates"],
        APP_DIRS=True,
        OPTIONS=dict(
            context_processors=[
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ]
        ),
    )
]
DATABASES = {
    "default": dict(
        ENGINE="django.db.backends.sqlite3",
        NAME=BASE_DIR / "db.sqlite3",
        OPTIONS=dict(transaction_mode="IMMEDIATE", timeout=15),
    )
}
AUTH_USER_MODEL = "accounts.User"
AUTHENTICATION_BACKENDS = ["accounts.backend.LocalBackend"]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LANGUAGE_CODE = "az"
TIME_ZONE = "Asia/Baku"
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
LOGIN_URL = "/login/"
LOGOUT_REDIRECT_URL = LOGIN_URL
CSRF_FAILURE_VIEW = "accounts.views.error"
