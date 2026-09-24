from django.contrib import admin
from django.utils.html import format_html

from .models import Document


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at', 'download')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at',)

    @admin.display(description='File')
    def download(self, document):
        return format_html('<a href="{}" target="_blank" rel="noopener">Open file</a>', document.file.url)
