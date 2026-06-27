from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name = models.CharField(max_length = 100)
    last_name = models.CharField(max_length = 100)
    email = models.EmailField(unique = True)
    designation = models.CharField(max_length = 100)
    salary = models.DecimalField(max_digits = 10, decimal_places = 2)
    created_at = models.DateTimeField(auto_now_add = True)
    modified_at = models.DateTimeField(auto_now = True)
# String representaion in Admin panel
    def __str__(self):
        return self.first_name  
    
class Education(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='educations')
    degree = models.CharField(max_length=100)
    institution = models.CharField(max_length=100)
    year_of_completion = models.IntegerField()
    
    def __str__(self):
        return f"{self.degree} from {self.institution}"