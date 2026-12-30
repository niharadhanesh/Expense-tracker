from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class Expense(models.Model):
    class Category(models.TextChoices):
        FOOD = 'food', 'Food'
        TRAVEL = 'travel', 'Travel'
        BILLS = 'bills', 'Bills'
        SHOPPING = 'shopping', 'Shopping'
        OTHER = 'other', 'Other'

    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2,
                                 validators=[MinValueValidator(0.01)])
    category = models.CharField(max_length=20, choices=Category.choices,
                                default=Category.OTHER)
    date = models.DateField(default=timezone.localdate)

    class Meta:
        ordering = ['-date', '-id']

    def __str__(self):
        return f'{self.title} - {self.amount}'
