from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group

from .models import Customer, Order, Payment

class CustomerForm(forms.ModelForm):
    """Form for creating and updating Customer records"""
    class Meta:
        model = Customer
        fields = ['customer_id', 'name', 'email', 'phone']
        widgets = {
            'customer_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., C-1001'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+1-555-0100'}),
        }
        labels = {
            'customer_id': 'Customer ID',
            'name': 'Full Name',
            'email': 'Email Address',
            'phone': 'Phone Number',
        }
    
    def clean_customer_id(self):
        customer_id = self.cleaned_data.get('customer_id')
        if not customer_id:
            raise forms.ValidationError("Customer ID is required.")
        # Check for uniqueness if this is a new instance
        if not self.instance.pk:
            if Customer.objects.filter(customer_id=customer_id).exists():
                raise forms.ValidationError("A customer with this ID already exists.")
        return customer_id
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise forms.ValidationError("Email is required.")
        return email.lower()

class OrderForm(forms.ModelForm):
    """Form for creating and updating Order records"""
    class Meta:
        model = Order
        fields = ['order_id', 'customer', 'total_amount', 'status']
        widgets = {
            'order_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., ORD-1001'}),
            'customer': forms.Select(attrs={'class': 'form-control'}),
            'total_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'status': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('placed', 'Placed'),
                ('confirmed', 'Confirmed'),
                ('shipped', 'Shipped'),
                ('delivered', 'Delivered'),
                ('cancelled', 'Cancelled'),
            ]),
        }
        labels = {
            'order_id': 'Order ID',
            'customer': 'Customer',
            'total_amount': 'Total Amount',
            'status': 'Order Status',
        }
    
    def clean_order_id(self):
        order_id = self.cleaned_data.get('order_id')
        if not order_id:
            raise forms.ValidationError("Order ID is required.")
        if not self.instance.pk:
            if Order.objects.filter(order_id=order_id).exists():
                raise forms.ValidationError("An order with this ID already exists.")
        return order_id
    
    def clean_total_amount(self):
        total_amount = self.cleaned_data.get('total_amount')
        if total_amount is None or total_amount <= 0:
            raise forms.ValidationError("Total amount must be greater than zero.")
        return total_amount

class PaymentForm(forms.ModelForm):
    """Form for creating and updating Payment records"""
    class Meta:
        model = Payment
        fields = ['payment_id', 'order', 'amount', 'method', 'success']
        widgets = {
            'payment_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., PAY-1001'}),
            'order': forms.Select(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'method': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('credit_card', 'Credit Card'),
                ('debit_card', 'Debit Card'),
                ('bank_transfer', 'Bank Transfer'),
                ('cash', 'Cash'),
                ('upi', 'UPI'),
                ('other', 'Other'),
            ]),
            'success': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'payment_id': 'Payment ID',
            'order': 'Order',
            'amount': 'Payment Amount',
            'method': 'Payment Method',
            'success': 'Payment Successful',
        }
    
    def clean_payment_id(self):
        payment_id = self.cleaned_data.get('payment_id')
        if not payment_id:
            raise forms.ValidationError("Payment ID is required.")
        if not self.instance.pk:
            if Payment.objects.filter(payment_id=payment_id).exists():
                raise forms.ValidationError("A payment with this ID already exists.")
        return payment_id
    
    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is None or amount <= 0:
            raise forms.ValidationError("Payment amount must be greater than zero.")
        return amount


User = get_user_model()


class SignupForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
    )
    reason = forms.CharField(
        label='How will you use this platform?',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Tell the admins why you need access...'}),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'first_name', 'last_name')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Username'})
        for field_name in ['password1', 'password2']:
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update({'class': 'form-control', 'placeholder': self.fields[field_name].label})


class AccessApprovalForm(forms.Form):
    groups = forms.ModelMultipleChoiceField(
        queryset=Group.objects.all(),
        required=False,
        widget=forms.SelectMultiple(attrs={'class': 'form-select', 'size': 4}),
        help_text='Choose which permission groups to assign upon approval.',
    )


