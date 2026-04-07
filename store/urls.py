from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('checkout/<int:product_id>/', views.create_checkout_session, name='checkout'),
    path('success/', views.success, name='success'),
    path('cancel/', views.cancel, name='cancel'),
]