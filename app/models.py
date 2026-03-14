from django.db import models

# Create your models here.
class Dept(models.Model):
    Dept_no=models.IntegerField(primary_key=True)
    Dept_name=models.CharField()
    Loc=models.CharField()

class Emp(models.Model):
    Dept_no=models.ForeignKey(Dept,on_delete=models.CASCADE)
    Emp_no=models.IntegerField(unique=True)
    Emp_name=models.CharField()
    Job=models.CharField()
    Mgr=models.ForeignKey('self',on_delete=models.CASCADE)
    Hiredate=models.DateField()
    Salary=models.DecimalField(max_digits=10,decimal_places=2)
    Commision=models.DecimalField(null=True,max_digits=10,decimal_places=2)

class Salgrade(models.Model):
    Grade=models.IntegerField()
    Hi_sal=models.DecimalField(max_digits=10,decimal_places=2)
    Low_sal=models.DecimalField(max_digits=10,decimal_places=2)