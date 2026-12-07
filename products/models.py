from django.db import models
from django.utils.text import slugify

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):

    class ProductType(models.TextChoices):
        PLANT = 'plant', 'Plant'
        ACCESSORY = 'accessory', 'Accessory'

    class Environment(models.TextChoices):
        INDOOR = 'indoor', 'Indoor'
        OUTDOOR = 'outdoor', 'Outdoor'
        BOTH = 'both', 'Indoor and outdoor'

    class CareLevel(models.TextChoices):
        EASY = 'easy', 'Easy'
        MODERATE = 'moderate', 'Moderate'
        ADVANCE = 'advance', 'Advance'

    class PlantType(models.TextChoices):
        FERN = 'fern', 'Fern'
        PALM = 'palm', 'Palm'
        SUCCULENT = 'succulent', 'Succulent'
        FLOWERING = 'flowering', 'Flowering plant'
        FOLIAGE = 'foliage', 'Foliage plant'

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )

    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    
    product_type = models.CharField(
        max_length=20,
        choices=ProductType.choices,
        default=ProductType.PLANT
    )
    environment = models.CharField(
        max_length=10,
        choices=Environment.choices,
        default=Environment.BOTH
    )
    care_level = models.CharField(
        max_length=10,
        choices=CareLevel.choices,
        default =CareLevel.EASY
    )
    plant_type = models.CharField(
        max_length=20,
        choices=PlantType.choices,
        blank=True
    )
    plant_height = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text='Height in centimetres'
    )

    safe_for_cats = models.BooleanField(default=False)
    safe_for_dogs = models.BooleanField(default=False)
    stock_quantity = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']


    def __str__(self):
        return self.name