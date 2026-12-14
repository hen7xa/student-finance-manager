from django import forms
from .models import Transaction, Budget

class TransactionForm(forms.ModelForm):
    amount = forms.DecimalField(min_value=1, max_digits=10, decimal_places=2)

    class Meta:
        model = Transaction
        fields = ["title", "amount", "type", "category", "date"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}

class BudgetForm(forms.ModelForm):
    amount = forms.DecimalField(label="Monthly budget", min_value=1, max_digits=10, decimal_places=2)

    class Meta:
        model = Budget
        fields = ["amount"]
