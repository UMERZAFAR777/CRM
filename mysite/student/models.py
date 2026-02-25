from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=20)
    city = models.CharField(max_length=20)
    email = models.EmailField(max_length=35,unique=True,null=True)
    phone = models.CharField(max_length=15)


    def __str__(self):
        return self.name+"--"+self.city
