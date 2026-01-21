from django.db import models

class Utale(models.Model):
    name = models.CharField(max_length=255)
    pd = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Crop(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    pincode = models.CharField(max_length=6)
    image = models.ImageField(upload_to='crop_images/')
    description = models.TextField()
    mobile_number = models.CharField(max_length=10)  # Added mobile number field
    admin = models.ForeignKey(Utale, on_delete=models.CASCADE)  # Link crop to admin

    def __str__(self):
        return self.name


class Consumer(models.Model):
    name=models.CharField(max_length=255)
    pdd=models.CharField(max_length=255)
    pin=models.IntegerField()
    
    
    def __str__(self):
        return self.name
    
    


class Cart(models.Model):
    consumer = models.ForeignKey(Consumer, on_delete=models.CASCADE)
    crop = models.ForeignKey(Crop, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.crop.name} in {self.consumer.name}'s cart"
    