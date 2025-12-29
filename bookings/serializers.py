from rest_framework import serializers
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):
    package_name = serializers.CharField(source='package.name', read_only=True)
    package_price = serializers.DecimalField(source='package.price', max_digits=10, decimal_places=2, read_only=True)
    


    class Meta:
        model = Booking
        fields = '__all__'

        read_only_fields = ('id', 'created_at', 'updated_at', 'status')

