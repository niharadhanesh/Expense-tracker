from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ExpenseForm
from .models import Expense


def expense_list(request):
    form = ExpenseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('expense_list')

    expenses = Expense.objects.all()
    category = request.GET.get('category')
    if category in Expense.Category.values:
        expenses = expenses.filter(category=category)

    return render(request, 'expenses/list.html', {
        'form': form,
        'expenses': expenses,
        'total': expenses.aggregate(total=Sum('amount'))['total'] or 0,
        'categories': Expense.Category.choices,
        'selected': category,
    })


def expense_edit(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    form = ExpenseForm(request.POST or None, instance=expense)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('expense_list')
    return render(request, 'expenses/edit.html', {'form': form})


@require_POST
def expense_delete(request, pk):
    get_object_or_404(Expense, pk=pk).delete()
    return redirect('expense_list')
