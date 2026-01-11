from django.urls import path
from .views.main_views import product_view

urlpatterns = [
    path('product/',product_view ,name='Product')
]
