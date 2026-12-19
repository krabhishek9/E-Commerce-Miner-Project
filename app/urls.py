from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    # this is the class bassed  urls hit
    path('',views.ProductView.as_view(), name='home'),
    # this is the function bassed urls hit
    path('product-detail/<int:pk>', views.ProductDetailView.as_view(), name='product-detail'),
    path('cart/', views.cart_view, name='add-to-cart'),
    path('cart/add/<int:pk>/', views.add_to_cart, name='cart-add'),
    path('cart/update/<int:pk>/', views.update_cart_quantity, name='cart-update'),
    path('cart/remove/<int:pk>/', views.remove_from_cart, name='cart-remove'),
    path('buy/', views.buy_now, name='buy-now'),
    path('profile/', views.profile, name='profile'),
    path('address/', views.address, name='address'),
    path('orders/', views.orders, name='orders'),
    path('changepassword/', views.change_password, name='changepassword'),
    path('mobile/', views.mobile, name='mobile'),
    path('mobile/<str:data>', views.mobile, name='mobiledata'),
    path('login/', views.login, name='login'),
    path('registration/', views.customerregistration, name='customerregistration'),
    path('checkout/', views.checkout, name='checkout'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
