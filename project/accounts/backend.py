from django.contrib.auth.backends import ModelBackend
from django.conf import settings


class LocalBackend(ModelBackend):
    def user_can_authenticate(self, user):
        return super().user_can_authenticate(user) and (
            settings.DEMO_MODE or not user.demo
        )
