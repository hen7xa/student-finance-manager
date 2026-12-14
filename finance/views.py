from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.utils import timezone
from .models import Transaction, Budget
from .forms import TransactionForm, BudgetForm

def total(items):
    return items.aggregate(t=Sum("amount"))["t"] or 0

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("dashboard")
    return render(request, "finance/form.html", {"form": form, "heading": "Create account"})

@login_required
def dashboard(request):
    items = Transaction.objects.filter(user=request.user).order_by("-date", "-id")
    income = total(items.filter(type="income"))
    expense = total(items.filter(type="expense"))
    today = timezone.localdate()
    month_spent = total(items.filter(type="expense", date__year=today.year, date__month=today.month))
    budget = Budget.objects.filter(user=request.user).first()
    by_category = items.filter(type="expense").values("category").annotate(t=Sum("amount")).order_by("-t")

    trend = {"labels": [], "income": [], "expense": []}
    for back in range(5, -1, -1):
        y, m = divmod(today.year * 12 + today.month - 1 - back, 12)
        month = items.filter(date__year=y, date__month=m + 1)
        trend["labels"].append(today.replace(year=y, month=m + 1, day=1).strftime("%b"))
        trend["income"].append(float(total(month.filter(type="income"))))
        trend["expense"].append(float(total(month.filter(type="expense"))))

    return render(request, "finance/dashboard.html", {
        "items": items, "income": income, "expense": expense, "balance": income - expense,
        "today": today, "month_spent": month_spent, "budget": budget,
        "left": budget.amount - month_spent if budget else None,
        "used": min(round(month_spent / budget.amount * 100), 100) if budget else 0,
        "trend": trend,
        "categories": {"labels": [c["category"] for c in by_category],
                       "values": [float(c["t"]) for c in by_category]},
    })

@login_required
def edit(request, pk=None):
    item = get_object_or_404(Transaction, pk=pk, user=request.user) if pk else None
    form = TransactionForm(request.POST or None, instance=item)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.user = request.user
        obj.save()
        messages.success(request, "Transaction saved.")
        return redirect("dashboard")
    heading = "Edit transaction" if pk else "Add transaction"
    return render(request, "finance/form.html", {"form": form, "heading": heading})

@login_required
def delete(request, pk):
    item = get_object_or_404(Transaction, pk=pk, user=request.user)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Transaction deleted.")
    return redirect("dashboard")

@login_required
def set_budget(request):
    budget = Budget.objects.filter(user=request.user).first()
    form = BudgetForm(request.POST or None, instance=budget)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.user = request.user
        obj.save()
        messages.success(request, "Budget saved.")
        return redirect("dashboard")
    return render(request, "finance/form.html", {"form": form, "heading": "Monthly budget"})
