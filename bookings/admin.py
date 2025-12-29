from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'customer_email', 'start_date', 'number_of_people', 'status', 'is_paid', 'total_amount', 'created_at')
    list_filter = ('status', 'is_paid', 'start_date')
    search_fields = ('customer_name', 'customer_email', 'customer_phone')