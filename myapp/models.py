from django.db import models


# Create your models here.

class Patient(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    dob = models.DateField()
    age = models.IntegerField()
    medicalhistory = models.TextField()
    gender = models.CharField()

    def __str__(self):
       return self.fullname



class Myappointment(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    date = models.DateTimeField()
    doctor = models.CharField(max_length=100)
    department=models.CharField(max_length=100)
    message=models.TextField()

    def __str__(self):
        return self.fullname
