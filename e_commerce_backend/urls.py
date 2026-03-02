from django.contrib import admin
from django.urls import path, include

import apps.user_auth.urls as user_auth_urls
import apps.product.urls as product_urls
import apps.cart.urls as cart_urls


urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include(user_auth_urls)),
    path('products/', include(product_urls)),
    path('cart/', include(cart_urls))
]
