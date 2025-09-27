from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=122)
    email = models.CharField(max_length=122)              
    phone = models.CharField(max_length=20, blank=True, null=True)  
    message = models.TextField(blank=True, null=True)

    date = models.DateField(auto_now_add=True) 

    def __str__(self):
        return self.name
    
    

class IceCream(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='icecreams/', blank=True, null=True)  

    def __str__(self):
        return self.name

