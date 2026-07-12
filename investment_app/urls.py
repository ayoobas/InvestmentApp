from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('', TemplateView.as_view(template_name='login.html'), name='frontend_login_root'),
    path('login/', TemplateView.as_view(template_name='login.html'), name='frontend_login'),
    path('register/', TemplateView.as_view(template_name='register.html'), name='frontend_register'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='frontend_dashboard'),
    path('invest/', TemplateView.as_view(template_name='investment.html'), name='frontend_invest'),
    path('dividends/', TemplateView.as_view(template_name='dividends.html'), name='frontend_dividends'),
    path('profile/', TemplateView.as_view(template_name='profile.html'), name='frontend_profile'),
    
    # Staff Frontend Views
    path('staff/register/', TemplateView.as_view(template_name='staff_register.html'), name='staff_frontend_register'),
    path('staff/login/', TemplateView.as_view(template_name='staff_login.html'), name='staff_frontend_login'),
    path('staff/dashboard/', TemplateView.as_view(template_name='staff_dashboard.html'), name='staff_frontend_dashboard'),
    path('staff/investors/', TemplateView.as_view(template_name='staff_investors.html'), name='staff_frontend_investors'),
    path('staff/investor/<int:pk>/', TemplateView.as_view(template_name='staff_investor_detail.html'), name='staff_frontend_investor_detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
