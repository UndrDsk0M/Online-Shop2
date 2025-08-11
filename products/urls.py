from django.urls import path
from .views import productAPI, productDetail, isStarAPI

urlpatterns = [
    path("products/", productAPI.as_view(), name='products_view'),
    path("stars/", isStarAPI.as_view(), name='stars_view'),
    path('g/', productDetail.as_view(), name='product_detail'),
]