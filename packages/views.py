from django.shortcuts import render
from rest_framework import viewsets, filters
from .models import Package
from rest_framework.response import Response
from .serializers import PackageSerializer

class PackageViewSet(viewsets.ModelViewSet):
    queryset = Package.objects.filter(is_active=True)
    serializer_class = PackageSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description', 'destination', 'country']
    ordering_fields = ['price', 'created_at']

    def list(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        featured_only = request.query_params.get('featured', None)
        if featured_only == 'true':
            queryset = queryset.filter(is_featured=True)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)