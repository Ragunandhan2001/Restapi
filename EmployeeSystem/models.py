from django.db import models
from django.contrib.auth.models import AbstractUser

class Employee(models.Model):
    name = models.CharField(max_length=50,null=True)
    age = models.IntegerField(default=1)
    department = models.CharField(max_length=100,null=True)
    salary = models.FloatField(default=0)

    def __str__(self):
        return self.name

class TaskDetail(models.Model):

    task_title = models.CharField(max_length=100, null=True)
    task_detail = models.CharField(max_length=100, null=True)
    employee_reference = models.ForeignKey(Employee, on_delete=models.SET_NULL,null=True)

    
class User(AbstractUser):

    age=models.IntegerField(default=0)
    

