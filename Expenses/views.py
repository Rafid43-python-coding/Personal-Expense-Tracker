from django.shortcuts import render,redirect,get_object_or_404

from django.http import HttpResponse
from .models import Expense
from django.db.models import Sum

from .forms import ExpenseForm
from django.contrib.auth.decorators import login_required




def home(request):
   search_query = request.GET.get('search')
   expenses = Expense.objects.filter
   if search_query:
        expenses = expenses.filter(title__contains=search_query)
   category = request.GET.get('category')
   if category:
        expenses = expenses.filter(category=category)
   total_expenses = Expense.objects.aggregate(
                Sum('account')
           )
   return render(request,'home.html',{
        'expenses' : expenses,
        'total_expenses' : total_expenses
        
   })
    
@login_required
def add_expense(request):
    if request.method  == "POST":
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('home')

    else:
            form = ExpenseForm()

    return render(request,'expense_form.html',{"form": form})

@login_required
def edit_expenses(request,id):
     expense = get_object_or_404(Expense,id=id),
     user=request.user
     if request.method  == "POST":
             form = ExpenseForm(request.POST,instance=expense)
             if form.is_valid():
                 form.save()
                 return redirect('home')
     
     else:
        form = ExpenseForm()
     
     return render(request,'expense_form.html',{"form": form})

@login_required
def delete_expenses(request, id):
     expense = get_object_or_404(Expense,id=id),
     user=request.user
     expense.delete()
     return redirect('home')

