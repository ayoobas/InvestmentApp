from django.contrib import admin

from . models import InvestorManager, Investor
from import_export.admin import ImportExportModelAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from import_export import resources
from django.http import HttpResponse
from django.contrib.auth.models import User
# Register your models here.
admin.site.site_header = 'Obaz Investment App'


@admin.register(Investor)
class InvestorModelAdmin(ImportExportModelAdmin):
    list_display = ('id','name','email','age','gender' , 'address','phone_number',
    'bank_account','passport','date_registered', 'is_active', 'is_staff')

