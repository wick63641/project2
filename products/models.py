from django.db import models

# Create your models here.
class CategoryModel(models.Model):
    cname = models.CharField(max_length=150)
    cimage = models.ImageField(upload_to='category/',default='default_product.png')
    is_delete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
class ProductsModel(models.Model):
    category = models.ForeignKey(CategoryModel,on_delete=models.CASCADE)
    pname = models.CharField(max_length=500)
    price = models.PositiveIntegerField()
    pdesc = models.TextField(max_length=2000)
    quantity = models.PositiveIntegerField()
    pimage = models.ImageField(upload_to='product/', default='default_product.png', null=True)
    is_available = models.BooleanField(default=True)
    trending = models.BooleanField(default=False)
    offer = models.BooleanField(default=False)
    is_delete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    