from django.shortcuts import render
from . models import Product
# Create your views here.

def product_search_view(request):
    query = request.GET.get('q')
    product_details = None

    if query:
        try:
            product_details = Product.objects.get(id=int(query))
        except:
            product_details = None

    context = {
        'product': product_details
    }

    return render(request, 'product_search_view.html', context)

def product_details_view(request,id):
    product_details = Product.objects.get(id=id)
    context = {
        'object': product_details
    }
    return render(request ,'product_details_view.html', context)