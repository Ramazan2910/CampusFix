from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    demo = models.BooleanField(default=False)

    @property
    def initials(self):
        return self.first_name[:1] + self.last_name[:1]
