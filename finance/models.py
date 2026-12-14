from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Transaction(models.Model):
    TYPES = [("income", "Income"), ("expense", "Expense")]
    CATEGORIES = [(c, c) for c in
        ["Pocket money", "Scholarship", "Part-time job", "Food", "Travel",
         "Books", "Fees", "Fun", "Other"]]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=10, choices=TYPES)
    category = models.CharField(max_length=30, choices=CATEGORIES)
    date = models.DateField(default=timezone.localdate)

    def __str__(self):
        return self.title

class Budget(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    amount = models.DecimalField("Monthly budget", max_digits=10, decimal_places=2)
