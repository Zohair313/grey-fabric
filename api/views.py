# pyrefly: ignore [missing-import]
from rest_framework import generics, filters
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Stock, ContactSettings
from .serializers import StockSerializer, ContactSettingsSerializer

class SettingsDetail(APIView):
    def get(self, request):
        settings = ContactSettings.objects.first()
        if not settings:
            settings = ContactSettings.objects.create()
        serializer = ContactSettingsSerializer(settings)
        return Response(serializer.data)

class StockPagination(PageNumberPagination):
    page_size = 6

class StockList(generics.ListAPIView):
    queryset = Stock.objects.all().order_by('-created_at')
    serializer_class = StockSerializer
    pagination_class = StockPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['ref_no', 'name']
