from django.contrib import admin
from django.urls import path, include # include add kiya

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('store.urls')), # Store ke urls connect kar diye
]