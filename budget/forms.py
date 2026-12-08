from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Transaction, MonthlyBudget, SavingsGoal


class StyledForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = (
                "form-select"
                if isinstance(field.widget, forms.Select)
                else "form-control"
            )


class TransactionForm(StyledForm):
    class Meta:
        model = Transaction
        fields = [
            "description", "transaction_type",
            "category", "amount", "date"
        ]
        widgets = {
            "date": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"}
            )
        }


class BudgetForm(StyledForm):
    class Meta:
        model = MonthlyBudget
        fields = ["limit"]


class SavingsForm(StyledForm):
    class Meta:
        model = SavingsGoal
        fields = ["name", "target", "saved"]


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]