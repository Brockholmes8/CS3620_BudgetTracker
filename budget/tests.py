from datetime import date
from decimal import Decimal
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Transaction, SavingsGoal, MonthlyBudget


class BudgetTrackerTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="student", password="TestPassword123!"
        )
        self.client.force_login(self.user)

    def test_dashboard(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)

    def test_add_transaction(self):
        response = self.client.post(reverse("add_transaction"), {
            "description": "Groceries",
            "transaction_type": "expense",
            "category": "Food",
            "amount": "50.00",
            "date": date.today().isoformat(),
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Transaction.objects.count(), 1)

    def test_dashboard_totals(self):
        Transaction.objects.create(
            user=self.user, description="Paycheck",
            transaction_type="income", category="Salary",
            amount=1000, date=date.today()
        )
        Transaction.objects.create(
            user=self.user, description="Food",
            transaction_type="expense", category="Food",
            amount=100, date=date.today()
        )
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.context["balance"], Decimal("900"))

    def test_user_privacy(self):
        other = User.objects.create_user(username="other")
        transaction = Transaction.objects.create(
            user=other, description="Private",
            transaction_type="expense", category="Other",
            amount=100, date=date.today()
        )
        response = self.client.get(
            reverse("edit_transaction", args=[transaction.pk])
        )
        self.assertEqual(response.status_code, 404)

    def test_savings_progress(self):
        goal = SavingsGoal.objects.create(
            user=self.user, name="Emergency Fund",
            target=1000, saved=250
        )
        self.assertEqual(goal.progress, 25)

    def test_monthly_budget(self):
        self.client.post(reverse("set_budget"), {"limit": "2000"})
        self.assertEqual(
            MonthlyBudget.objects.get(user=self.user).limit,
            Decimal("2000")
        )

    def test_login_required(self):
        self.client.logout()
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_delete_transaction(self):
        item = Transaction.objects.create(
            user=self.user, description="Test",
            transaction_type="expense", category="Other",
            amount=10, date=date.today()
        )
        self.client.post(
            reverse("delete_transaction", args=[item.pk])
        )
        self.assertFalse(
            Transaction.objects.filter(pk=item.pk).exists()
        )