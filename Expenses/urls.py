from django.urls import path
from .import views
from .views import edit_expenses,delete_expenses

urlpatterns = [ 
    path('home/',views.home,name='home'),
    path('add/',views.add_expense,name='add_expenses'),
    path('edit/<int:id>/',views.edit_expenses,name='edit_expenses'),
    path('delete/<int:id>/',views.delete_expenses,name='delete_expenses')

]




