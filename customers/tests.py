from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from decimal import Decimal
from .models import Customer, Order, Payment, CreditProfile, update_credit_profile
from .forms import CustomerForm, OrderForm, PaymentForm

class CustomerModelTest(TestCase):
    """Test cases for Customer model"""
    
    def setUp(self):
        self.customer = Customer.objects.create(
            customer_id='C-1001',
            name='Test Customer',
            email='test@example.com',
            phone='+1-555-0100'
        )
    
    def test_customer_creation(self):
        self.assertEqual(str(self.customer), 'Test Customer')
        self.assertEqual(self.customer.customer_id, 'C-1001')
        self.assertTrue(self.customer.created_at)
    
    def test_customer_unique_id(self):
        with self.assertRaises(Exception):
            Customer.objects.create(
                customer_id='C-1001',  # Duplicate
                name='Another Customer',
                email='another@example.com',
                phone='+1-555-0101'
            )

class OrderModelTest(TestCase):
    """Test cases for Order model"""
    
    def setUp(self):
        self.customer = Customer.objects.create(
            customer_id='C-1001',
            name='Test Customer',
            email='test@example.com',
            phone='+1-555-0100'
        )
        self.order = Order.objects.create(
            order_id='ORD-1001',
            customer=self.customer,
            total_amount=Decimal('100.00'),
            status='placed'
        )
    
    def test_order_creation(self):
        self.assertEqual(str(self.order), 'ORD-1001')
        self.assertEqual(self.order.customer, self.customer)
        self.assertEqual(self.order.total_amount, Decimal('100.00'))

class PaymentModelTest(TestCase):
    """Test cases for Payment model"""
    
    def setUp(self):
        self.customer = Customer.objects.create(
            customer_id='C-1001',
            name='Test Customer',
            email='test@example.com',
            phone='+1-555-0100'
        )
        self.order = Order.objects.create(
            order_id='ORD-1001',
            customer=self.customer,
            total_amount=Decimal('100.00')
        )
        self.payment = Payment.objects.create(
            payment_id='PAY-1001',
            order=self.order,
            amount=Decimal('50.00'),
            method='credit_card',
            success=True
        )
    
    def test_payment_creation(self):
        self.assertEqual(str(self.payment), 'PAY-1001')
        self.assertEqual(self.payment.order, self.order)
        self.assertTrue(self.payment.success)

class CreditProfileTest(TestCase):
    """Test cases for CreditProfile and update logic"""
    
    def setUp(self):
        self.customer = Customer.objects.create(
            customer_id='C-1001',
            name='Test Customer',
            email='test@example.com',
            phone='+1-555-0100'
        )
    
    def test_credit_profile_auto_creation(self):
        Order.objects.create(
            order_id='ORD-1001',
            customer=self.customer,
            total_amount=Decimal('100.00')
        )
        update_credit_profile(self.customer)
        
        profile = CreditProfile.objects.get(customer=self.customer)
        self.assertEqual(profile.total_spent, Decimal('100.00'))
        self.assertEqual(profile.total_orders, 1)
        self.assertEqual(profile.outstanding_balance, Decimal('100.00'))
    
    def test_credit_score_calculation(self):
        # Create order
        order = Order.objects.create(
            order_id='ORD-1001',
            customer=self.customer,
            total_amount=Decimal('100.00')
        )
        # Create successful payment
        Payment.objects.create(
            payment_id='PAY-1001',
            order=order,
            amount=Decimal('100.00'),
            method='credit_card',
            success=True
        )
        update_credit_profile(self.customer)
        
        profile = CreditProfile.objects.get(customer=self.customer)
        self.assertEqual(profile.outstanding_balance, Decimal('0.00'))
        self.assertGreaterEqual(profile.credit_score, 300)
        self.assertLessEqual(profile.credit_score, 850)
        self.assertIn(profile.risk_level, ['Low', 'Medium', 'High'])

class CustomerFormTest(TestCase):
    """Test cases for CustomerForm"""
    
    def test_valid_form(self):
        form_data = {
            'customer_id': 'C-2001',
            'name': 'New Customer',
            'email': 'new@example.com',
            'phone': '+1-555-0200'
        }
        form = CustomerForm(data=form_data)
        self.assertTrue(form.is_valid())
    
    def test_invalid_email(self):
        form_data = {
            'customer_id': 'C-2001',
            'name': 'New Customer',
            'email': 'invalid-email',
            'phone': '+1-555-0200'
        }
        form = CustomerForm(data=form_data)
        self.assertFalse(form.is_valid())
    
    def test_duplicate_customer_id(self):
        Customer.objects.create(
            customer_id='C-2001',
            name='Existing Customer',
            email='existing@example.com',
            phone='+1-555-0200'
        )
        form_data = {
            'customer_id': 'C-2001',
            'name': 'New Customer',
            'email': 'new@example.com',
            'phone': '+1-555-0201'
        }
        form = CustomerForm(data=form_data)
        self.assertFalse(form.is_valid())

class OrderFormTest(TestCase):
    """Test cases for OrderForm"""
    
    def setUp(self):
        self.customer = Customer.objects.create(
            customer_id='C-1001',
            name='Test Customer',
            email='test@example.com',
            phone='+1-555-0100'
        )
    
    def test_valid_form(self):
        form_data = {
            'order_id': 'ORD-2001',
            'customer': self.customer.id,
            'total_amount': Decimal('150.00'),
            'status': 'placed'
        }
        form = OrderForm(data=form_data)
        self.assertTrue(form.is_valid())
    
    def test_invalid_amount(self):
        form_data = {
            'order_id': 'ORD-2001',
            'customer': self.customer.id,
            'total_amount': Decimal('-10.00'),
            'status': 'placed'
        }
        form = OrderForm(data=form_data)
        self.assertFalse(form.is_valid())

class PaymentFormTest(TestCase):
    """Test cases for PaymentForm"""
    
    def setUp(self):
        self.customer = Customer.objects.create(
            customer_id='C-1001',
            name='Test Customer',
            email='test@example.com',
            phone='+1-555-0100'
        )
        self.order = Order.objects.create(
            order_id='ORD-1001',
            customer=self.customer,
            total_amount=Decimal('100.00')
        )
    
    def test_valid_form(self):
        form_data = {
            'payment_id': 'PAY-2001',
            'order': self.order.id,
            'amount': Decimal('50.00'),
            'method': 'credit_card',
            'success': True
        }
        form = PaymentForm(data=form_data)
        self.assertTrue(form.is_valid())

class ViewTest(TestCase):
    """Test cases for views"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.customer = Customer.objects.create(
            customer_id='C-1001',
            name='Test Customer',
            email='test@example.com',
            phone='+1-555-0100'
        )
    
    def test_home_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome')
    
    def test_login_required_for_customers_list(self):
        response = self.client.get(reverse('customers_list'))
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_customers_list_authenticated(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customers_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Customer')
    
    def test_customer_create_get(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customer_create'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Create Customer')
    
    def test_customer_create_post(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(reverse('customer_create'), {
            'customer_id': 'C-2001',
            'name': 'New Customer',
            'email': 'new@example.com',
            'phone': '+1-555-0200'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.assertTrue(Customer.objects.filter(customer_id='C-2001').exists())
    
    def test_login_view(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Login')
    
    def test_login_post(self):
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after login
    
    def test_logout_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302)  # Redirect after logout

class URLTest(TestCase):
    """Test cases for URL patterns"""
    
    def test_home_url(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_login_url(self):
        response = self.client.get('/login/')
        self.assertEqual(response.status_code, 200)
    
    def test_customers_list_url(self):
        response = self.client.get('/customers-list/')
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_customer_create_url(self):
        response = self.client.get('/customers/create/')
        self.assertEqual(response.status_code, 302)  # Redirect to login

