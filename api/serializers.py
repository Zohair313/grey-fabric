# pyrefly: ignore [missing-import]
from rest_framework import serializers
from .models import Stock, FabricColor, ContactSettings

class ContactSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactSettings
        fields = '__all__'

class FabricColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = FabricColor
        fields = ['color_name', 'quantity']

class StockSerializer(serializers.ModelSerializer):
    colors = FabricColorSerializer(many=True, read_only=True)
    stock = serializers.CharField(source='stock_quantity') # Mapping for frontend compatibility
    
    class Meta:
        model = Stock
        fields = '__all__'
