
from django.db import models

class Department(models.Model):
    department_name = models.CharField(max_length=100)

    def __str__(self):
        return self.department_name


class Student(models.Model):
    name = models.CharField(max_length=100)
    rollno = models.IntegerField()
    course = models.CharField(max_length=100)

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    
    photo = models.ImageField(
    upload_to='students/',
    blank=True,
    null=True)
    def __str__(self):
            return self.name
