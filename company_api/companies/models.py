from django.db import models
from django.core.validators import MinLengthValidator, EmailValidator, URLValidator

class Company(models.Model):
    company_name = models.CharField(
        max_length=255,
        validators=[MinLengthValidator(5)]
    )
    email = models.EmailField(validators=[EmailValidator()])
    company_code = models.CharField(max_length=50, unique=True, blank=True, null=True)
    website = models.URLField(blank=True, null=True, validators=[URLValidator()])
    created_time = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Auto-generate company_code if the user did not provide one
        if not self.company_code:
            base = self.company_name.replace(" ", "_").lower()
            number = Company.objects.count() + 1
            self.company_code = f"{base}_{number}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.company_name
