from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, reverse_lazy
from django.views.generic import RedirectView, TemplateView

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('privacy-policy/', TemplateView.as_view(template_name='privacy-policy.html'), name='privacy_policy'),
    path('terms-and-conditions/', TemplateView.as_view(template_name='terms-and-conditions.html'), name='terms'),
    path('privacy-policy.html', RedirectView.as_view(url=reverse_lazy('privacy_policy'), permanent=False)),
    path('terms-and-conditions.html', RedirectView.as_view(url=reverse_lazy('terms'), permanent=False)),
    path(
        'blog/do-you-need-a-website-kenya/',
        TemplateView.as_view(template_name='blog/do-you-need-a-website-kenya/index.html'),
        name='website_article',
    ),
    path(
        'research/vibe-coding-security-checklist',
        TemplateView.as_view(template_name='research/vibe-coding-security-checklist/index.html'),
        name='vibe_coding_checklist',
    ),
    path('admin/', admin.site.urls),
    path('api/documents/', include('library.urls')),
    path('products/', TemplateView.as_view(template_name='products.html'), name='products'),
    path('kenyaworks/', RedirectView.as_view(url=reverse_lazy('products'), permanent=True)),
    path('articles/', TemplateView.as_view(template_name='articles.html'), name='articles'),
    path('research/', TemplateView.as_view(template_name='research.html'), name='research'),
    path('careers/', views.careers, name='careers'),
    path('careers/thank-you/', views.careers_thank_you, name='careers_thank_you'),
]

handler404 = 'korva_backend.views.page_not_found'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    urlpatterns += staticfiles_urlpatterns()
