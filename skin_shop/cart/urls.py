from django.urls import path
from . import views

app_name = "cart"

urlpatterns = [
    path("", views.cart_page, name="detail"),         # повна сторінка
    path("items/", views.cart_items, name="items"),   # HTMX partial
    path("add/", views.add_to_cart, name="add"),
    path("update/", views.update_cart_item, name="update"),
    path("remove/", views.remove_from_cart, name="remove"),
    path("checkout/", views.checkout, name="checkout"),
    path("orders/", views.order_history, name="orders"),
    path("orders/<int:order_id>/", views.order_detail, name="order_detail"),
]

#TODO orders urls  


 

