from django.shortcuts import render
from .models import Product

def home(request):
    submitted = False
    context = {}
    
    if request.method == 'POST':
        # Provide a default empty string '' if the key is missing
        product_name = request.POST.get('product_name', '').strip()
        quantity = request.POST.get('quantity', 0)
        price = request.POST.get('price', 0)
        product_type = request.POST.get('product_type', 'Electronics')
        total_price = int(quantity) * int(price)
        
        # Only set submitted to True if we actually have data
        if product_name:
            submitted = True
            context = {
                'product': product_name,
                'quantity': quantity,
                'price': price,
                'product_type': product_type,
                'total_price': total_price,
            }
            
    context['submitted'] = submitted
    return render(request, 'home.html', context)

