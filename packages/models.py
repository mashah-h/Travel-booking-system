from django.db import models
from django.core.validators import MinValueValidator


# Create your models here.
class Package(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    duration_days = models.PositiveIntegerField()
    destination = models.CharField(max_length=200)
    country = models.CharField(max_length=100)
    

    includes = models.TextField(help_text="What is included in the package", blank=True)
    excludes = models.TextField(help_text="What is excluded from the package", blank=True)

    main_image = models.ImageField(upload_to='package_images/', null=True, blank=True)
    gallery_images = models.TextField(blank=True, help_text="Comma-separated image paths")


    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)


    # Special offers
    discount_percentage = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        default=0.0,
        validators=[MinValueValidator(0.0)]
    )


    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.name
    

    @property
    def discounted_price(self):
        if self.discount_percentage > 0:
            discount_amount = (self.discount_percentage / 100) * self.price
            return self.price - discount_amount
        return self.price
    

    class Meta:
        ordering = ['-created_at']