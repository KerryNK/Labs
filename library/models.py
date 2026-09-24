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
