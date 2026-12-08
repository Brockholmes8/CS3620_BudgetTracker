from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class Transaction(models.Model):
    TYPES = [
        ("income", "Income"),
        ("expense", "Expense"),
    ]

    CATEGORIES = [
        ("Salary", "Salary"),
        ("Housing", "Housing"),
        ("Food", "Food"),
        ("Gas", "Gas"),
        ("Bills", "Bills"),
        ("Shopping", "Shopping"),
        ("Entertainment", "Entertainment"),
        ("Other", "Other"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    description = models.CharField(max_length=200)
    transaction_type = models.CharField(max_length=10, choices=TYPES)
    category = models.CharField(max_length=30, choices=CATEGORIES)
    amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )
    date = models.DateField()

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return self.description


class MonthlyBudget(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    limit = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )

    def __str__(self):
        return f"{self.user.username}'s Budget"


class SavingsGoal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    target = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )
    saved = models.DecimalField(
        max_digits=10, decimal_places=2, default=0,
        validators=[MinValueValidator(Decimal("0.00"))]
    )

    @property
    def progress(self):
        if self.target:
            return min(100, round(self.saved / self.target * 100))
        return 0

    def __str__(self):
        return self.name