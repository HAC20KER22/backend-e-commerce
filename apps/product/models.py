from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255, null = False)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name
    
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="category")
    name = models.CharField(max_length=255, null = True)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.PositiveIntegerField(null = False)
    stock = models.PositiveBigIntegerField(default = 0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


