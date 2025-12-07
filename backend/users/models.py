
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255, blank=True)
    avatar = models.URLField(blank=True, null=True)
    
    # Simple subscription tracking (detailed info in payments app)
    is_pro = models.BooleanField(default=False)
    
    # Usage tracking
    tokens_used = models.IntegerField(default=0)
    images_generated = models.IntegerField(default=0)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email
