from django.contrib import admin
from django.utils.html import format_html

from .models import Document, Inquiry


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at', 'download')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at',)

    @admin.display(description='File')
    def download(self, document):
        return format_html('<a href="{}" target="_blank" rel="noopener">Open file</a>', document.file.url)


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'organisation', 'location', 'inquiry_type', 'consent_given', 'created_at')
    list_filter = ('inquiry_type', 'consent_given', 'created_at')
    search_fields = ('full_name', 'email', 'organisation', 'location', 'portfolio_url', 'message')
    readonly_fields = ('created_at',)
