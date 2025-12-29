from django.db import models
from packages.models import Package

# Create your models here.

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('canceled', 'Canceled'),
        ('completed', 'Completed'),
    ]

    package = models.ForeignKey(Package, on_delete=models.CASCADE, null=True, blank=True)

    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=15)


    number_of_people = models.PositiveIntegerField()
    start_date = models.DateField()
    special_requests = models.TextField(blank=True, null=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"Booking #{self.id} - {self.customer_name}"
    
    def save(self, *args, **kwargs):
        if not self.total_amount and self.package:
            self.total_amount = self.package.discounted_price * self.number_of_people
        super().save(*args, **kwargs)
    class Meta:
        ordering = ['-created_at']



