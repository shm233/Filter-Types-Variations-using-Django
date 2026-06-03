from django.shortcuts import render
from django.db.models import Q
from product.models import *

# Create your views here.

def home_page_search(request):
    product = ProductModel.objects.all()
    search_product = request.GET.get('search_product')
    
    if search_product:
        product = ProductModel.objects.filter(
            Q(brand__icontains=search_product) |
            Q(product_name__icontains=search_product)
        )
    
    if not search_product:
        search_product = "everywhere"
    
    context = {
        'product' : product,
        'search_product' : search_product
    }
    return render(request, 'home.html', context)

def product_list(request):
    product = ProductModel.objects.all()
    status_name = request.GET.get('status_name')
    
    if status_name:
        product = ProductModel.objects.filter(status = status_name)
    
    if not status_name:
        status_name = "currently present"
 
    context = {
        'product' : product,
        'status_name' : status_name
    }
    return render(request, 'productlist.html', context)
