from .serializers import BlogSerializer
from rest_framework import viewsets, filters, permissions
from rest_framework.response import Response
from .models import Blog


# Create your views here.
class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.filter(is_published=True)
    serializer_class = BlogSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content', 'author']
    ordering_fields = ['created_at', 'updated_at']
    lookup_field = 'slug'


    def list(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        featured_only = request.query_params.get('featured', None)
        
        if featured_only == 'true':
            queryset = queryset.filter(is_featured=True)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAdminUser]
        return [permission() for permission in permission_classes]