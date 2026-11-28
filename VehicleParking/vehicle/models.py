from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Category(models.Model):
    categoryname = models.CharField(max_length=50)
    rate_per_hour = models.IntegerField()

    def __str__(self):
        return self.categoryname


class Vehicle(models.Model):
    parkingnumber = models.CharField(max_length=20)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    vehiclecompany = models.CharField(max_length=50)
    regno = models.CharField(max_length=20)
    ownername = models.CharField(max_length=50)
    ownercontact = models.CharField(max_length=15)
    pdate = models.DateField()
    intime = models.CharField(max_length=50)
    outtime = models.CharField(max_length=50)
    parkingcharge = models.CharField(max_length=50)
    remark = models.CharField(max_length=500)
    status = models.CharField(max_length=20)
    def __str__(self):
        return self.parkingnumber

    intime = models.DateTimeField(auto_now_add=True)
    outtime = models.DateTimeField(null=True, blank=True)

    total_fee = models.FloatField(default=0)

    def parking_duration(self):
        """Returns parking duration in hours"""
        if self.outtime:
            duration = self.outtime - self.intime
            return duration.total_seconds() / 3600
        return 0

    def calculate_fee(self):
        """Calculates fee based on duration and category rate"""
        hours = self.parking_duration()
        return round(hours * self.category.rate_per_hour, 2)




