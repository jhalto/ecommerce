
from django.shortcuts import render

from products.models import Product

def home_view(request):
    products = Product.objects.all()
    context = {
        'objects': products
    }

     
    return render(request, "home_view.html", context)