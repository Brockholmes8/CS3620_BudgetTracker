from datetime import date
from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Sum, Q
from django.views.decorators.http import require_POST
from .models import Transaction, MonthlyBudget, SavingsGoal
from .forms import TransactionForm, BudgetForm, SavingsForm, RegisterForm


def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    form = RegisterForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("dashboard")

    return render(request, "registration/register.html", {"form": form})


@login_required
def dashboard(request):
    today = date.today()

    transactions = Transaction.objects.filter(
        user=request.user,
        date__year=today.year,
        date__month=today.month
    )

    income = transactions.filter(
        transaction_type="income"
    ).aggregate(total=Sum("amount"))["total"] or Decimal("0")

    expenses = transactions.filter(
        transaction_type="expense"
    ).aggregate(total=Sum("amount"))["total"] or Decimal("0")

    categories = transactions.filter(
        transaction_type="expense"
    ).values("category").annotate(total=Sum("amount")).order_by("-total")

    budget = MonthlyBudget.objects.filter(user=request.user).first()
    budget_limit = budget.limit if budget else Decimal("0")

    percentage = round(expenses / budget_limit * 100) if budget_limit else 0

    context = {
        "income": income,
        "expenses": expenses,
        "balance": income - expenses,
        "recent": transactions[:5],
        "labels": [item["category"] for item in categories],
        "values": [float(item["total"]) for item in categories],
        "budget_limit": budget_limit,
        "percentage": percentage,
        "bar_width": min(100, percentage),
        "month": today.strftime("%B %Y"),
        "goals": SavingsGoal.objects.filter(user=request.user),
    }

    return render(request, "budget/dashboard.html", context)


@login_required
def transactions(request):
    items = Transaction.objects.filter(user=request.user)
    search = request.GET.get("q", "")
    kind = request.GET.get("type", "")

    if search:
        items = items.filter(
            Q(description__icontains=search) |
            Q(category__icontains=search)
        )

    if kind in ["income", "expense"]:
        items = items.filter(transaction_type=kind)

    return render(request, "budget/transactions.html", {
        "transactions": items,
        "search": search,
        "kind": kind,
    })


@login_required
def add_transaction(request):
    form = TransactionForm(
        request.POST or None,
        initial={"date": date.today()}
    )

    if request.method == "POST" and form.is_valid():
        transaction = form.save(commit=False)
        transaction.user = request.user
        transaction.save()
        messages.success(request, "Transaction added.")
        return redirect("transactions")

    return render(request, "budget/form.html", {
        "form": form, "title": "Add Transaction",
        "back": "transactions"
    })


@login_required
def edit_transaction(request, pk):
    transaction = get_object_or_404(
        Transaction, pk=pk, user=request.user
    )
    form = TransactionForm(request.POST or None, instance=transaction)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Transaction updated.")
        return redirect("transactions")

    return render(request, "budget/form.html", {
        "form": form, "title": "Edit Transaction",
        "back": "transactions"
    })


@login_required
@require_POST
def delete_transaction(request, pk):
    transaction = get_object_or_404(
        Transaction, pk=pk, user=request.user
    )
    transaction.delete()
    messages.success(request, "Transaction deleted.")
    return redirect("transactions")


@login_required
def set_budget(request):
    budget = MonthlyBudget.objects.filter(user=request.user).first()
    form = BudgetForm(request.POST or None, instance=budget)

    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False)
        item.user = request.user
        item.save()
        messages.success(request, "Monthly budget saved.")
        return redirect("dashboard")

    return render(request, "budget/form.html", {
        "form": form, "title": "Monthly Budget",
        "back": "dashboard"
    })


@login_required
def savings(request):
    goals = SavingsGoal.objects.filter(user=request.user)
    return render(request, "budget/savings.html", {"goals": goals})


@login_required
def add_goal(request):
    form = SavingsForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        goal = form.save(commit=False)
        goal.user = request.user
        goal.save()
        return redirect("savings")

    return render(request, "budget/form.html", {
        "form": form, "title": "Add Savings Goal",
        "back": "savings"
    })


@login_required
def edit_goal(request, pk):
    goal = get_object_or_404(
        SavingsGoal, pk=pk, user=request.user
    )
    form = SavingsForm(request.POST or None, instance=goal)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("savings")

    return render(request, "budget/form.html", {
        "form": form, "title": "Update Savings Goal",
        "back": "savings"
    })


@login_required
@require_POST
def delete_goal(request, pk):
    goal = get_object_or_404(
        SavingsGoal, pk=pk, user=request.user
    )
    goal.delete()
    return redirect("savings")


@login_required
@require_POST
def sample_data(request):
    if Transaction.objects.filter(user=request.user).exists():
        messages.info(request, "Sample data requires an empty transaction history.")
        return redirect("dashboard")

    samples = [
        ("Paycheck", "income", "Salary", 1600),
        ("Second Paycheck", "income", "Salary", 1600),
        ("Rent", "expense", "Housing", 950),
        ("Groceries", "expense", "Food", 350),
        ("Gas", "expense", "Gas", 200),
        ("Internet", "expense", "Bills", 70),
        ("Clothes", "expense", "Shopping", 130),
        ("Entertainment", "expense", "Entertainment", 150),
    ]

    for description, kind, category, amount in samples:
        Transaction.objects.create(
            user=request.user,
            description=description,
            transaction_type=kind,
            category=category,
            amount=amount,
            date=date.today()
        )

    MonthlyBudget.objects.get_or_create(
        user=request.user, defaults={"limit": 2500}
    )

    SavingsGoal.objects.get_or_create(
        user=request.user,
        name="Emergency Fund",
        defaults={"target": 1000, "saved": 250}
    )

    messages.success(request, "Sample data added.")
    return redirect("dashboard")