from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    phone_number = models.CharField(max_length=13, null=False)
    public_uid = models.UUIDField(
        default = uuid.uuid4,
        editable = False,
        unique= True,
    )
    full_name = models.CharField(max_length=100, null = False, default="No Name Set")



