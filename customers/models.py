from decimal import Decimal

from django.conf import settings
from django.db import models
from django.db.models import Sum
from django.utils import timezone

class Customer(models.Model):
    customer_id = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = [
        ('placed', 'Placed'),
        ('confirmed', 'Confirmed'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    order_id = models.CharField(max_length=64, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='placed')

    def __str__(self):
        return self.order_id

class Payment(models.Model):
    METHOD_CHOICES = [
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('bank_transfer', 'Bank Transfer'),
        ('cash', 'Cash'),
        ('upi', 'UPI'),
        ('other', 'Other'),
    ]
    
    payment_id = models.CharField(max_length=64, unique=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=50, choices=METHOD_CHOICES)
    success = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.payment_id

class CreditProfile(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='credit_profile')
    total_spent = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    total_orders = models.PositiveIntegerField(default=0)
    avg_order_value = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    total_paid = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    outstanding_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    credit_score = models.PositiveIntegerField(default=0)
    risk_level = models.CharField(max_length=20, default='Unknown')
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.customer.name} - Score Data"


class AccessRequest(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_APPROVED = 'approved'
    STATUS_REJECTED = 'rejected'
    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_APPROVED, 'Approved'),
        (STATUS_REJECTED, 'Rejected'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='access_request',
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    note = models.TextField(blank=True)
    requested_at = models.DateTimeField(auto_now_add=True)
    decided_at = models.DateTimeField(null=True, blank=True)
    decided_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='approved_requests',
    )

    class Meta:
        ordering = ['-requested_at']

    def __str__(self):
        return f"AccessRequest({self.user.username}, {self.status})"

    def reject(self, decided_by):
        self.status = self.STATUS_REJECTED
        self.decided_at = timezone.now()
        self.decided_by = decided_by
        self.save()

        user = self.user
        user.is_active = False
        user.groups.clear()
        user.save()

def update_credit_profile(customer):
    orders = customer.orders.all()
    total_orders = orders.count()
    totals = orders.aggregate(total_spent=Sum('total_amount'))
    total_spent = totals['total_spent'] or Decimal('0.00')

    payments_success = Payment.objects.filter(order__customer=customer, success=True)
    payments_failed = Payment.objects.filter(order__customer=customer, success=False)
    payments_totals = payments_success.aggregate(total_paid=Sum('amount'))
    total_paid = payments_totals['total_paid'] or Decimal('0.00')

    avg_order_value = (total_spent / total_orders) if total_orders else Decimal('0.00')
    outstanding_balance = total_spent - total_paid
    if outstanding_balance < Decimal('0.00'):
        outstanding_balance = Decimal('0.00')

    credit_score = 650
    utilization_ratio = Decimal('0.00')
    if total_spent > 0:
        utilization_ratio = outstanding_balance / total_spent

    if utilization_ratio <= Decimal('0.20'):
        credit_score += 150
    elif utilization_ratio <= Decimal('0.50'):
        credit_score += 75
    else:
        credit_score -= min(int(utilization_ratio * Decimal('200')), 150)

    credit_score += min(total_orders * 10, 50)
    credit_score -= payments_failed.count() * 50
    credit_score = max(300, min(850, int(credit_score)))

    if credit_score >= 750:
        risk_level = 'Low'
    elif credit_score >= 600:
        risk_level = 'Medium'
    else:
        risk_level = 'High'

    CreditProfile.objects.update_or_create(
        customer=customer,
        defaults={
            'total_spent': total_spent,
            'total_orders': total_orders,
            'avg_order_value': avg_order_value,
            'total_paid': total_paid,
            'outstanding_balance': outstanding_balance,
            'credit_score': credit_score,
            'risk_level': risk_level,
        }
    )