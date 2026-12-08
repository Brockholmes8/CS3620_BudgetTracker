from django.contrib import admin
from .models import Transaction, MonthlyBudget, SavingsGoal

admin.site.register(Transaction)
admin.site.register(MonthlyBudget)
admin.site.register(SavingsGoal)