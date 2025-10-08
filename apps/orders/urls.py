# apps/orders/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.urls import path
from .views import (
    order_list,
    delete_orders,
    # archived_orders,
    permanently_delete_orders,
    restore_orders,
    checkout_view,
    order_confirmation_view,
    my_orders_view,
    update_order_status,
    customer_orders_management,
    order_details_api,
)
from .manual_views import (
    manual_order_management,
    create_manual_order,
    manual_order_details_api,
    update_manual_order,
    delete_manual_orders,
)

app_name = 'orders'

urlpatterns = [
    # Regular order paths
    path('delete/', delete_orders, name='delete_orders'),
    # path('archive/', archived_orders, name='archived_orders'),
    path('permanent-delete/', permanently_delete_orders, name='permanent_delete_orders'),
    path('restore/', restore_orders, name='restore_orders'),
    path('checkout/', checkout_view, name='checkout'),
    path('confirmation/<int:order_id>/', order_confirmation_view, name='order_confirmation'),
    path('my-orders/', my_orders_view, name='my_orders'),
    path('orders/update-status/<int:order_id>/', update_order_status, name='update_order_status'),
    path('customer-orders/', customer_orders_management, name='customer_orders_management'),
    path('api/order-details/<int:order_id>/', order_details_api, name='order_details_api'),
    # Add the missing API endpoint for status updates
    path('api/update-status/<int:order_id>/', update_order_status, name='api_update_order_status'),

    # Manual Order Management (Staff) - NEW ROUTES
    path('manual/', manual_order_management, name='manual_order_management'),
    path('manual/create/', create_manual_order, name='create_manual_order'),
    path('manual/api/details/<int:order_id>/', manual_order_details_api, name='manual_order_details_api'),
    path('manual/api/update/<int:order_id>/', update_manual_order, name='update_manual_order'),
    path('manual/api/delete/', delete_manual_orders, name='delete_manual_orders'),
]