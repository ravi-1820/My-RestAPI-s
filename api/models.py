from django.db import models
from django.utils import timezone

# Create your models here.
class Register(models.Model):
    Name = models.CharField(max_length=30)
    Email = models.EmailField()
    Mobile = models.CharField(max_length=10, unique=True)
    Gender = models.CharField(max_length=10, choices =[
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other')
    ]
    )
    Password = models.CharField(max_length=10)
    Profile = models.ImageField(default ='', upload_to= 'Profile/')

    def __str__(self):
        return self.Name    
    
class Login(models.Model):
    Email = models.EmailField()
    Password = models.CharField(max_length=10)

    def __str__(self):
        return self.Email

class Product(models.Model):
    pcategory = models.CharField(max_length=30, choices= [
        ('Cement', 'Cement'),
        ('Bricks', 'Bricks'),
        ('Rebars', 'Rebars'),
        ('Soil', 'Soil'),
        ('Pathhar', 'Pathhar'),
        ('Concrete Block', 'Concrete Block')
    ]
    )
    pcompany = models.CharField(max_length=20)
    pname = models.CharField(max_length=30)
    pprice = models.IntegerField()
    pdesc = models.TextField()
    pimage = models.ImageField(default='', upload_to= 'product/')

    def __str__(self):
        return self.pname
    
class Wishlist(models.Model):
    user = models.ForeignKey(Register, on_delete = models.CASCADE)
    product = models.ForeignKey(Product, on_delete= models.CASCADE)
    time = models.DateTimeField(default= timezone.now)
    
    def __str__(self):
        return self.user
    
class Cart(models.Model):
    user = models.ForeignKey(Register, on_delete = models.CASCADE)
    product = models.ForeignKey(Product, on_delete = models.CASCADE)
    time = models.DateTimeField(default = timezone.now)
    total = models.PositiveBigIntegerField()
    qty = models.PositiveBigIntegerField(default=1)
    payment = models.BooleanField(default=False)

    def __str__(self):
        return self.user
    