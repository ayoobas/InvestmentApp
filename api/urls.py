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
]
