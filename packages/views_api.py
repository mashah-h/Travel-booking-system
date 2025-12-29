from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from django.db.models import Count, Sum
from .models import Package
from bookings.models import Booking
from blogs.models import Blog

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_dashboard_data(request):
    """Get overview data for admin dashboard"""
    
    # Package statistics
    total_packages = Package.objects.count()
    active_packages = Package.objects.filter(is_active=True).count()
    featured_packages = Package.objects.filter(is_featured=True).count()
    
    # Booking statistics
    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status='pending').count()
    confirmed_bookings = Booking.objects.filter(status='confirmed').count()
    total_revenue = Booking.objects.filter(is_paid=True).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Blog statistics
    total_blogs = Blog.objects.count()
    published_blogs = Blog.objects.filter(is_published=True).count()
    featured_blogs = Blog.objects.filter(is_featured=True).count()
    
    # Recent bookings
    recent_bookings = Booking.objects.select_related('package').order_by('-created_at')[:5]
    recent_bookings_data = [
        {
            'id': booking.id,
            'customer_name': booking.customer_name,
            'package_name': booking.package.name,
            'status': booking.status,
            'total_amount': float(booking.total_amount),
            'created_at': booking.created_at
        }
        for booking in recent_bookings
    ]
    
    return Response({
        'packages': {
            'total': total_packages,
            'active': active_packages,
            'featured': featured_packages
        },
        'bookings': {
            'total': total_bookings,
            'pending': pending_bookings,
            'confirmed': confirmed_bookings,
            'revenue': float(total_revenue)
        },
        'blogs': {
            'total': total_blogs,
            'published': published_blogs,
            'featured': featured_blogs
        },
        'recent_bookings': recent_bookings_data
    })