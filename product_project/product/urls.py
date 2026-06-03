from django.urls import path
from product.views import *

urlpatterns = [
    path('', home_page_search, name='home_page'),
    path('product_list/', product_list, name='product_list'),
]
