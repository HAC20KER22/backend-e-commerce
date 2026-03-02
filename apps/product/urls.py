from django.urls import path
from apps.product.views import ProductDetailView, ProductView, CategoryView, CategoryDetailView

urlpatterns = [
    path(
        '',
        ProductView.as_view(),
        name="list_product",
    ),
    path(
        '<slug:slug>/',
        ProductDetailView.as_view(),
        name="list_product",
    ),
    path(
        'category/',
        CategoryView.as_view(),
        name="list_product",
    ),
    path(
        'category/<slug:slug>/',
        CategoryDetailView.as_view(),
        name="list_product",
    ),
]