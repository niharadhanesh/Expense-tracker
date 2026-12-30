from django.test import TestCase
from django.urls import reverse

from .models import Expense


class ExpenseTests(TestCase):
    def setUp(self):
        self.expense = Expense.objects.create(title='Lunch', amount=120, category='food')

    def test_list_shows_expense_and_total(self):
        response = self.client.get(reverse('expense_list'))
        self.assertContains(response, 'Lunch')
        self.assertEqual(response.context['total'], 120)

    def test_add_expense(self):
        self.client.post(reverse('expense_list'), {
            'title': 'Bus', 'amount': '30', 'category': 'travel', 'date': '2026-01-01'})
        self.assertEqual(Expense.objects.count(), 2)

    def test_negative_amount_rejected(self):
        self.client.post(reverse('expense_list'), {
            'title': 'Bad', 'amount': '-5', 'category': 'food', 'date': '2026-01-01'})
        self.assertEqual(Expense.objects.count(), 1)

    def test_edit_expense(self):
        self.client.post(reverse('expense_edit', args=[self.expense.pk]), {
            'title': 'Dinner', 'amount': '200', 'category': 'food', 'date': '2026-01-01'})
        self.expense.refresh_from_db()
        self.assertEqual(self.expense.title, 'Dinner')

    def test_delete_requires_post(self):
        url = reverse('expense_delete', args=[self.expense.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.assertEqual(Expense.objects.count(), 0)
