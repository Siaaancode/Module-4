from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Product

# Create your views here.

def index(request):
    products = Product.objects.filter(featured=True)[:6]

    context = {
        'products': products,
    }

    return render(request, 'products/index.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)

    return render(request, 'products/product_detail.html', {
        'product': product
    })