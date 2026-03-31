from django.shortcuts import render, redirect
from . models import Product
from decimal import Decimal , InvalidOperation
# Create your views here.


# def product_create_view(request):

#     if request.method == 'POST':
#         title = request.POST.get("title")
#         des = request.POST.get("des")
#         price = request.POST.get("price")

#         if price:
#             try:
#                 price = float(price)
#             except:
#                 price = float(0)

#         Product.objects.create(
#             title=title,
#             des=des,
#             price=price
#         )

#     return render(request, 'product_create_view.html')
def product_create_view(request):
    if request.method == 'POST':
        title = request.POST.get("title", "").strip()
        des = request.POST.get("des", "").strip()
        price_input = request.POST.get("price", "").strip()

        # Validate title
        if not title:
            return render(request, 'product_create_view.html', {
                'error': 'Title is required'
            })

        # Convert price safely
        if price_input:
            try:
                price = Decimal(price_input)
            except InvalidOperation:
                return render(request, 'product_create_view.html', {
                    'error': 'Enter a valid price'
                })
        else:
            price = Decimal('0.00')  # default price if nothing entered

        # Create product
        Product.objects.create(
            title=title,
            des=des if des else None,
            price=price
        )

       

    return render(request, 'product_create_view.html')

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