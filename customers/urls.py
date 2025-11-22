# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import CustomerViewSet, OrderViewSet, PaymentViewSet, CreditProfileViewSet
# from django.contrib import admin
#
# router = DefaultRouter()
# router.register('customers', CustomerViewSet)
# router.register('orders', OrderViewSet)
# router.register('payments', PaymentViewSet)
# router.register('profiles', CreditProfileViewSet)
#
# # urlpatterns = [
# #     path('', include(router.urls)),
# # ]
#
# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/', include('customers.urls')),          # REST API
#     path('', include('customers.urls_frontend')),     # Frontend pages
# ]
#



from django.contrib import admin           # ← Add this line
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CustomerViewSet,
    OrderViewSet,
    PaymentViewSet,
    CreditProfileViewSet,
)

router = DefaultRouter()
router.register('customers', CustomerViewSet)
router.register('orders', OrderViewSet)
router.register('payments', PaymentViewSet)
router.register('profiles', CreditProfileViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),                  # Admin dashboard
    path('api/', include(router.urls)),               # REST API endpoints
    path('', include('customers.urls_frontend')),     # Frontend templates
]
