from django.db import models

# Base Model (Parent)
class Vehicle_Fields(models.Model):
    brand = models.CharField(max_length=100)
    price = models.FloatField()
 
    def vehicle_info(self):
        return f"{self.brand} costs {self.price}"
 
    def __str__(self):
        return self.vehicle_info()
    

#Child Model: Car
class Car(Vehicle_Fields):
    doors = models.IntegerField()
 
    # Method Overriding
    def vehicle_info(self):
        return f"{self.brand} Car has {self.doors} doors and costs {self.price}."
 
    def __str__(self):
        return self.vehicle_info()

 
#Child Model: Motorcycle 
class Motorcycle(Vehicle_Fields):
    helmet_included = models.BooleanField(default=False)
 
    # Method Overriding
    def vehicle_info(self):
        return f"{self.brand} motorcycle costs {self.price}."
 
    def __str__(self):
        return self.vehicle_info()