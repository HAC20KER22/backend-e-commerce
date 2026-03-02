from django.contrib import admin
from apps.product.models import Category, Product


class ProductAdmin():
    pass

class CategoryAdmin():
    pass

admin.site.register(Product)
admin.site.register(Category)