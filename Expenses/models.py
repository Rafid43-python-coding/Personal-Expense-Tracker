from django.db import models

# Create your models here.
class Expense(models.Model):
    title = models.CharField(max_length=100)
    account = models.DecimalField(max_digits=10,decimal_places=2)
    category = models.CharField(max_length=50,
                                choices=[
                                    ('food', 'Food'),
                                    ('Travel', 'Travel'),
                                    ('Shopping','Shopping'),
                                    ('Education','Education'),
                                    ('healthcare','Healthcare')
                                ]
    
)
    
    date = models.DateField() 

    user = models.ForeignKey(
      'auth.User',
       on_delete=models.CASCADE,
       null=True,
       blank=True
)