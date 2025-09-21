
from django.urls import path
from . import views

app_name = 'ecommerce'

urlpatterns = [
path('',views.product_list,name="product_list"),
path('post/new ',views.product_create,name="product_create"),
]