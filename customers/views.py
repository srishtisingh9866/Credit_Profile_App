from rest_framework import viewsets
from .models import Customer, Order, Payment, CreditProfile
from .serializers import *
from .models import update_credit_profile

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

    def perform_create(self, serializer):
        customer = serializer.save()
        update_credit_profile(customer)

    def perform_update(self, serializer):
        customer = serializer.save()
        update_credit_profile(customer)

    def perform_destroy(self, instance):
        super().perform_destroy(instance)
        # No need to update profile as cascade will remove it

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def perform_create(self, serializer):
        order = serializer.save()
        update_credit_profile(order.customer)

    def perform_update(self, serializer):
        order = serializer.save()
        update_credit_profile(order.customer)

    def perform_destroy(self, instance):
        customer = instance.customer
        super().perform_destroy(instance)
        update_credit_profile(customer)

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

    def perform_create(self, serializer):
        payment = serializer.save()
        update_credit_profile(payment.order.customer)

    def perform_update(self, serializer):
        payment = serializer.save()
        update_credit_profile(payment.order.customer)

    def perform_destroy(self, instance):
        customer = instance.order.customer
        super().perform_destroy(instance)
        update_credit_profile(customer)

class CreditProfileViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CreditProfile.objects.all()
    serializer_class = CreditProfileSerializer