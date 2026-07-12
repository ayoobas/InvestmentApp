from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('invest/', views.invest, name='invest'),
    path('investments/', views.investments, name='investments'),
    path('profile/', views.profile, name='profile'),
    path('pay-dividend/', views.pay_dividend, name='pay_dividend'),
    path('dividends/', views.dividends, name='dividends'),
    
    # Staff Endpoints
    path('staff/register/', views.staff_register_view, name='staff_register'),
    path('staff/login/', views.staff_login_view, name='staff_login'),
    path('staff/logout/', views.staff_logout_view, name='staff_logout'),
    path('staff/dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('staff/investors/', views.staff_investors_list, name='staff_investors'),
    path('staff/investor/<int:pk>/', views.staff_investor_detail, name='staff_investor_detail'),
]
