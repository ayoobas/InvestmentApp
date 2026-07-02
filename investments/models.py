from django.db import models
from django.conf import settings

class InvestmentPackage(models.Model):
    name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    roi_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    duration_months = models.IntegerField()

    def __str__(self):
        return f"{self.name} - £{self.amount}"

class Investment(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Running', 'Running'),
        ('Completed', 'Completed'),
    )
    investor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='investments')
    package = models.ForeignKey(InvestmentPackage, on_delete=models.SET_NULL, null=True, blank=True)
    investment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    roi_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    expected_profit = models.DecimalField(max_digits=10, decimal_places=2)
    total_maturity = models.DecimalField(max_digits=10, decimal_places=2)
    investment_date = models.DateTimeField(auto_now_add=True)
    maturity_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.investor.email} - {self.investment_amount} ({self.status})"

class Dividend(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Paid', 'Paid'),
    )
    investment = models.ForeignKey(Investment, on_delete=models.CASCADE, related_name='dividends')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"Dividend for {self.investment.id} - {self.amount} ({self.status})"
