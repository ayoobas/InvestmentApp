from django.contrib import admin

from . models import  Dividend, InvestmentPackage,Investment
from import_export.admin import ImportExportModelAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from import_export import resources
from django.http import HttpResponse
from django.contrib.auth.models import User
# Register your models here.
admin.site.site_header = 'Obaz Investment App'


@admin.register(InvestmentPackage)
class InvestmentPackageAdmin(ImportExportModelAdmin):
    list_display = ('id','name','amount','roi_percentage', 'duration_months')

@admin.register(Investment)
class InvestmentAdmin(ImportExportModelAdmin):
    list_display = ('id','investor','package','investment_amount', 'expected_profit',
    'total_maturity', 'investment_date', 'maturity_date', 'status')

@admin.register(Dividend)
class DividendAdmin(ImportExportModelAdmin):
    list_display = ('id','investment','amount','payment_date', 'status')
