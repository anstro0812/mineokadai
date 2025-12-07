from django.db import models
from accounts.models import CustomUser

# Create your models here.
class Words(models.Model):
    user = models.ForeignKey(
        CustomUser,
        verbose_name='ユーザー',
        on_delete = models.CASCADE
    )

    word = models.CharField(
        verbose_name='単語',
        max_length=20,
        blank=False
    )

    HTread = models.CharField(
        verbose_name='読み方',
        max_length=40,
        blank=True,
        null=True
    )

    mean = models.TextField(
        verbose_name='意味',
        max_length=50,
        blank=False
    )

    def __str__(self):
        return self.word