from rest_framework import viewsets, status, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Booking
from .serializers import BookingSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            package = serializer.validated_data.get('package')
            number_of_people = serializer.validated_data.get('number_of_people')
            total_amount = package.discounted_price * number_of_people

            booking = serializer.save(total_amount=total_amount)
            return Response(self.get_serializer(booking).data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # Allow anyone to create bookings, but only admins to view/list
    def get_permissions(self):
        if self.action == 'create':
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAdminUser]
        return [permission() for permission in permission_classes]
    
    def create(self, request):
        """Create a new booking (public endpoint)"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():

            package = serializer.validated_data['package']
            number_of_people = serializer.validated_data['number_of_people']
            total_amount = package.discounted_price * number_of_people
            

            booking = serializer.save(total_amount=total_amount)
            return Response(BookingSerializer(booking).data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAdminUser])
    def confirm(self, request, pk=None):
        """Admin action to confirm a booking"""
        booking = self.get_object()
        booking.status = 'confirmed'
        booking.save()
        return Response({'status': 'booking confirmed'})
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAdminUser])
    def cancel(self, request, pk=None):
        """Admin action to cancel a booking"""
        booking = self.get_object()
        booking.status = 'canceled'
        booking.save()
        return Response({'status': 'booking canceled'})