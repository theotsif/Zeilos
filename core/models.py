from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=255)
    afm = models.CharField(max_length=9)
    address = models.TextField()

class Employee(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    afm = models.CharField(max_length=9)
    amka = models.CharField(max_length=11)
    hire_date = models.DateField()
    employment_type = models.CharField(max_length=20, choices=[
        ('full_time', 'Full-time'),
        ('part_time', 'Part-time'),
        ('seasonal', 'Seasonal'),
    ])
