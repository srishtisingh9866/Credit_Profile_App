from django.urls import path, re_path
from . import views_frontend

urlpatterns = [
    path('', views_frontend.home, name='home'),
    
    # Authentication URLs
    path('login/', views_frontend.user_login, name='login'),
    path('logout/', views_frontend.user_logout, name='logout'),
    path('signup/', views_frontend.signup_request, name='signup'),
    path('signup/pending/', views_frontend.signup_pending, name='signup_pending'),
    path('access-requests/', views_frontend.access_requests_dashboard, name='access_requests'),
    
    # Customer URLs with regex patterns
    path('customers-list/', views_frontend.customers_list, name='customers_list'),
    path('customers/create/', views_frontend.customer_create, name='customer_create'),
    re_path(r'^customers/edit/(?P<pk>\d+)/$', views_frontend.customer_edit, name='customer_edit'),
    re_path(r'^customers/delete/(?P<pk>\d+)/$', views_frontend.customer_delete, name='customer_delete'),
    
    # Order URLs
    path('orders-list/', views_frontend.orders_list, name='orders_list'),
    path('orders/create/', views_frontend.order_create, name='order_create'),
    re_path(r'^orders/edit/(?P<pk>\d+)/$', views_frontend.order_edit, name='order_edit'),
    re_path(r'^orders/delete/(?P<pk>\d+)/$', views_frontend.order_delete, name='order_delete'),
    
    # Payment URLs
    path('payments-list/', views_frontend.payments_list, name='payments_list'),
    path('payments/create/', views_frontend.payment_create, name='payment_create'),
    re_path(r'^payments/edit/(?P<pk>\d+)/$', views_frontend.payment_edit, name='payment_edit'),
    re_path(r'^payments/delete/(?P<pk>\d+)/$', views_frontend.payment_delete, name='payment_delete'),
    
    # Profile URLs
    path('profiles-list/', views_frontend.profiles_list, name='profiles_list'),
]
