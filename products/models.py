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

    class CareLevel(models.TextChoices):
        EASY = 'easy', 'Easy'
        MODERATE = 'moderate', 'Moderate'
        ADVANCE = 'advance', 'Advance'

    class WateringRequirement(models.TextChoices):
        VERY_LOW = 'very_low', 'Very low'
        LOW = 'low', 'Low'
        MODERATE = 'moderate', 'Moderate'
        HIGH = 'high', 'High'
        VERY_HIGH = 'very_high', 'Very high'

    class LightRequirement(models.TextChoices):
        LOW = 'low', 'Low light'
        PARTIAL_SHADE = 'partial_shade', 'Partial shade'
        BRIGHT_INDIRECT = 'bright_indirect', 'Bright indirect light'
        DIRECT = 'direct', 'Direct sunlight'

    class PlantType(models.TextChoices):
        FERN = 'fern', 'Fern'
        PALM = 'palm', 'Palm'
        SUCCULENT = 'succulent', 'Succulent'
        FLOWERING = 'flowering', 'Flowering plant'
        FOLIAGE = 'foliage', 'Foliage plant'

    class PlantHeight(models.TextChoices):
        SMALL = 'small', 'Small'
        MEDIUM = 'medium', 'Medium'
        LARGE = 'large', 'Large'
        EXTRA_LARGE = 'extra_large', 'Extra_large'

    class Price(models.TextChoices):
        UNDER_10 = 'under_10', 'Under_10'
        BETWEEN_10_25 = '10_25', '10_25'
        BETWEEN_125_50 = '25_50', '25_50'
        OVER_50 = 'over_50', 'Over_50'

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )

    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)

    image = models.ImageField(
        upload_to='products/',
        blank=False,
        null=False
    )
    
    product_type = models.CharField(
        max_length=20,
        choices=ProductType.choices,
        default=ProductType.PLANT
    )
    environment = models.CharField(
        max_length=10,
        choices=Environment.choices,
        default=Environment
    )
    care_level = models.CharField(
        max_length=10,
        choices=CareLevel.choices,
        default =CareLevel.EASY
    )
    light_requirement = models.CharField(
        max_length=20,
        choices=LightRequirement.choices,
        default=LightRequirement.BRIGHT_INDIRECT
    )
    watering_requirement = models.CharField(
        max_length=20,
        choices=WateringRequirement.choices,
        default=WateringRequirement.MODERATE
    )
    plant_type = models.CharField(
        max_length=20,
        choices=PlantType.choices,
        blank=True
    )
    plant_height = models.CharField(
        max_length=20,
        choices=PlantHeight.choices,
        null=True,
        blank=True,
        help_text='Height in centimetres'
    )

    stock_quantity = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['name']


    def __str__(self):
        return self.name