from django.core.validators import FileExtensionValidator
from django.db import models


class Document(models.Model):
    CATEGORY_CHOICES = [
        ('Research', 'Research'),
        ('Blog', 'Blog'),
        ('Field Notes', 'Field notes'),
        ('Working Paper', 'Working paper'),
    ]

    title = models.CharField(max_length=180)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    description = models.TextField()
    file = models.FileField(
        upload_to='library/%Y/%m/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx', 'md'])],
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Inquiry(models.Model):
    INQUIRY_TYPE_CHOICES = [
        ('launch', 'Product launch updates'),
        ('demo', 'Demo request'),
        ('partnership', 'Partnership'),
        ('media', 'Media / press'),
        ('general', 'General inquiry'),
        ('career', 'Career interest'),
    ]

    full_name = models.CharField(max_length=120)
    email = models.EmailField(max_length=254)
    organisation = models.CharField(max_length=160, blank=True)
    location = models.CharField(max_length=160, blank=True)
    portfolio_url = models.URLField(max_length=500, blank=True)
    consent_given = models.BooleanField(default=False)
    inquiry_type = models.CharField(max_length=30, choices=INQUIRY_TYPE_CHOICES)
    message = models.TextField()
    referral_source = models.CharField(max_length=160, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name}: {self.inquiry_type}'
