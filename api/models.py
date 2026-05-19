# pyrefly: ignore [missing-import]
from django.db import models

class Stock(models.Model):
    ref_no = models.CharField(max_length=50, blank=True, null=True)
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    composition = models.CharField(max_length=200, blank=True, null=True)
    construction = models.CharField(max_length=200, blank=True, null=True)
    special_process = models.CharField(max_length=200, blank=True, null=True)
    finish = models.CharField(max_length=200, blank=True, null=True)
    
    # Grey vs Dyed
    is_grey = models.BooleanField(default=True)
    is_dyed = models.BooleanField(default=False)
    
    photo_color_ref = models.CharField(max_length=100, blank=True, null=True)
    fabric_width = models.CharField(max_length=50, blank=True, null=True)
    price_per_meter = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    validity_days = models.IntegerField(default=30)
    
    weight = models.CharField(max_length=50)
    stock_quantity = models.CharField(max_length=50) # Renamed 'stock' field to 'stock_quantity' to avoid conflict with model name
    image = models.ImageField(upload_to='stocks/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ref_no or ''} - {self.name}"

class FabricColor(models.Model):
    stock_item = models.ForeignKey(Stock, related_name='colors', on_delete=models.CASCADE, null=True, blank=True)
    color_name = models.CharField(max_length=100)
    quantity = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.color_name} ({self.quantity})"

class ContactSettings(models.Model):
    karachi_number = models.CharField(max_length=20, default="923222548132", help_text="Karachi WhatsApp")
    lahore_number = models.CharField(max_length=20, default="923001234567", help_text="Lahore WhatsApp")
    faisalabad_number = models.CharField(max_length=20, default="923111234567", help_text="Faisalabad WhatsApp")
    default_message = models.TextField(default="Hello Grey! I am interested in your fabric collections.")

    class Meta:
        verbose_name = "WhatsApp Settings"
        verbose_name_plural = "WhatsApp Settings"

    def __str__(self):
        return "Global WhatsApp Settings"

class FeaturedStock(models.Model):
    stock_item = models.OneToOneField(Stock, on_delete=models.CASCADE, related_name='featured', null=True, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "Home Page Stock"
        verbose_name_plural = "Home Page Stocks"

    def __str__(self):
        return f"Home: {self.stock_item.name}"
