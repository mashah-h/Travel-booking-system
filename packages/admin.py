from django.contrib import admin
from .models import Package
# Register your models here.

@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'price', 'is_featured', 'is_active', 'created_at')
    list_filter = ('is_featured', 'is_active', 'destination', 'country')
    search_fields = ('name', 'description', 'destination', 'country')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)

