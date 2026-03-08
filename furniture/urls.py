from django.urls import path
from . import views

app_name = 'furniture'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    
    # Unified Collection (Handles both Categories and Products)
    path('collections/', views.collection_view, name='product_list'),
    path('collections/<slug:slug>/', views.collection_view, name='product_detail'),
    
    # Cart and Checkout
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('payment/success/', views.payment_success, name='payment_success'),
    
    # Redirects for old patterns or common mistakes
    path('product/<slug:slug>/', views.collection_view),
    path('products/<slug:slug>/', views.collection_view),
    path('products/', views.collection_view),
]
