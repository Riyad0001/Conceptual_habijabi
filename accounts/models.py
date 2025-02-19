from django.db import models
from django.contrib.auth.models import User,AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    USER_TYPE_CHOICES=(
        ('admin','Admin'),
        ('editor','Editor'),
        ('viewer','Viewer'),
    )
    user_type=models.CharField(max_length=39,choices=USER_TYPE_CHOICES,default='viewer')