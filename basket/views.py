from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product
# Create your views here.

def view_basket(request):
    basket = request.session.get('basket', {})

    products = Product.objects.filter(id__in=basket.keys())

    

    basket_items = []
    basket_total = Decimal('0.00')

    for product in products:
        quantity = basket.get(str(product.id), 0)

        if quantity > 0:
            item_total = product.price * quantity
            basket_total += item_total

            basket_items.append({
                'product': product,
                'quantity': quantity,
                'item_total': item_total,
            })
    return render(request, 'basket/basket.html', {
        'basket_items': basket_items,
        'basket_total': basket_total,
    })

def add_to_basket(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    basket = request.session.get('basket', {})
    product_id = str(product_id)

    quantity = int(request.POST.get('quantity', 1))

    if quantity < 1:
        quantity = 1

    basket[product_id] = basket.get(product_id, 0) + quantity

    request.session['basket'] = basket
    request.session.modified = True

    return redirect('view_basket')

def update_basket(request, product_id):
    basket = request.session.get('basket', {})
    product_id = str(product_id)

    if product_id in basket:
        quantity = int(request.POST.get('quantity', 1))

        if quantity > 0:
            basket[product_id] = quantity
        else:
            basket.pop(product_id)

    request.session['basket'] = basket
    request.session.modified = True

    return redirect('view_basket')

def remove_from_basket(request, product_id):
    basket = request.session.get('basket', {})
    product_id = str(product_id)

    basket.pop(product_id, None)

    request.session['basket'] = basket
    request.session.modified = True

    return redirect('view_basket')