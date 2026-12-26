from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Product

# Create your views here.

def index(request):
    products = Product.objects.filter(featured=True)[:8]

    context = {
        'products': products,
    }

    return render(request, 'products/index.html', context)

def products_list(request):
    products = Product.objects.all()

    # Price filter
    price = request.GET.get('price')
    
    if price == 'under_10':
        products = products.filter(price__lt=10)
    
    elif price == '10_25':
        products = products.filter(price__gte=10, price__lte=25)
    
    elif price == '25_50':
        products = products.filter(price__gt=25, price__lte=50)
    
    elif price == 'over_50':
        products = products.filter(price__gt=50)

    # Plant height filter
    plant_height = request.GET.get('plant_height')
    if plant_height:
        products = products.filter(plant_height=plant_height)

    # Care level filter
    care_level = request.GET.get('care_level')
    if care_level:
        products = products.filter(care_level=care_level)

    # Plant type filter
    plant_type = request.GET.get('plant_type')
    if plant_type:
        products = products.filter(plant_type=plant_type)

    # Environment filter
    environment = request.GET.get('environment')
    if environment:
        products = products.filter(environment=environment)

    # Light requirement filter
    light_requirement = request.GET.get('light_requirement')
    if light_requirement:
        products = products.filter(light_requirement=light_requirement)

    # Watering requirement filter
    watering_requirement = request.GET.get('watering_requirement')
    if watering_requirement:
        products = products.filter(watering_requirement=watering_requirement)

    # Sorting
    sort = request.GET.get('sort')

    if sort == 'price_ascending':
        products = products.order_by('price')
    elif sort == 'price_descending':
        products = products.order_by('-price')
    elif sort == 'name':
        products = products.order_by('name')
    elif sort == 'newest':
        products = products.order_by('-created_at')

    return render(request, 'products/products_list.html', {
        'products': products,
    })

def product_details(request, slug):
    product = get_object_or_404(Product, slug=slug)

    return render(request, 'products/product_details.html', {
        'product': product,
    })