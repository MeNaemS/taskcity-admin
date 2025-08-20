from django.db import models
from django.core.validators import MinLengthValidator


# Create your models here.
class BotUsers(models.Model):
    id: models.IntegerField = models.AutoField(primary_key=True)
    user_id: models.CharField = models.CharField(
        max_length=32,
        unique=True,
        null=False,
        blank=False,
        verbose_name="User ID"
    )
    first_name: models.CharField = models.CharField(
        max_length=256,
        null=True, 
        blank=True,
        verbose_name="First Name"
    )
    last_name: models.CharField = models.CharField(
        max_length=256,
        null=True, 
        blank=True,
        verbose_name="Last Name"
    )
    username: models.CharField = models.CharField(
        max_length=256,
        validators=[MinLengthValidator(1)],
        null=True,
        blank=True,
        verbose_name="Username"
    )

    def __str__(self) -> str:
        if self.username:
            return f"@{self.username}"
        return f"{self.first_name} {self.last_name or ""}".strip()
    
    class Meta:
        db_table = "bot_users"
        verbose_name = "Bot User"
        verbose_name_plural = "Bot Users"
        ordering = ["user_id"]
