# pyrefly: ignore [missing-import]
from django.urls import path
from .views import StockList, SettingsDetail

urlpatterns = [
    path('stocks/', StockList.as_view(), name='stock-list'),
    path('settings/', SettingsDetail.as_view(), name='settings-detail'),
]
