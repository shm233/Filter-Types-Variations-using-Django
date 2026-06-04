from django.shortcuts import render
from django.db.models import Q
from product_app.models import *

# Create your views here.

def dashboard_view(request):
    product = ProductDataModel.objects.all()
    search = request.GET.get('search')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    if search:
        product = ProductDataModel.objects.filter(
            Q(name__icontains = search) |
            Q(category__name__icontains = search)
        )
    
    if min_price:
        product = ProductDataModel.objects.filter(price__gt=min_price)
    elif max_price:
        product = ProductDataModel.objects.filter(price__lt=max_price)
    
    if min_price and max_price:
        product = ProductDataModel.objects.filter(price__range=(min_price, max_price))
    
    dictionary = {
        'clothes' : product,
        'search' : search,
        'min_price' : min_price,
        'max_price' : max_price,
    }
    return render(request, 'dashboard.html', dictionary)

def product_list(request):
    product = ProductDataModel.objects.all()
    filter = request.GET.get('filter')
    if filter:
        product = ProductDataModel.objects.filter(status=filter)
    if not filter:
        filter = "All Products"
    
    dictionary = {
        'clothes' : product,
        'filter' : filter,
    }
    return render(request, 'product-list.html', dictionary)
