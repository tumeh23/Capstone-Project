from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home-page'),
    path('shop/', views.shop_product, name='shop_product'),
    path('login/', views.LogIn.as_view(), name='login'),
    path('accounts/signup/', views.signup, name='signup'),
    path('shop/edit', views.EditPproduct.as_view(), name='edit_product' ),
    path('shop/edit/create', views.ProductCreate.as_view(), name='create-product'),
    path('shop/edit/<int:pk>/update', views.ProductUpdate.as_view(), name='update-product'),
    path('shop/edit/<int:pk>/delete', views.ProductDelete.as_view(), name='delete-product'),
    path('shop/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('shop/cart', views.cart_view, name='cart'),
    path('cart/update/<int:product_id>/', views.update_cart, name='update_cart'),
    path('cart/order/', views.OrderProduct.as_view(), name="order"),
]
