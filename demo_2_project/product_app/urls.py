from django.urls import path
from product_app.views import *

urlpatterns = [
    path('', dashboard_view, name='dashboard_view'),
    path('product/', product_list, name='product_list'),
]
