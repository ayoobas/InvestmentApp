from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('', TemplateView.as_view(template_name='login.html'), name='frontend_login'),
    path('register/', TemplateView.as_view(template_name='register.html'), name='frontend_register'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='frontend_dashboard'),
    path('invest/', TemplateView.as_view(template_name='investment.html'), name='frontend_invest'),
    path('dividends/', TemplateView.as_view(template_name='dividends.html'), name='frontend_dividends'),
    path('profile/', TemplateView.as_view(template_name='profile.html'), name='frontend_profile'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
