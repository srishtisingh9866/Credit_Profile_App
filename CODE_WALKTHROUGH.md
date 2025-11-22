# Line-by-Line Code Walkthrough
## Understanding Every Single Line

This document explains every important line of code in the project.

---

## 📁 File: `customers/models.py`

### Imports Section
```python
from decimal import Decimal
```
**Line 1:** Imports `Decimal` class for precise decimal calculations (important for money!)
- Why? Regular floats can have rounding errors (0.1 + 0.2 = 0.30000000000000004)
- Decimal prevents this: `Decimal('0.1') + Decimal('0.2') = Decimal('0.3')`

```python
from django.db import models
```
**Line 3:** Imports Django's model classes
- `models.Model` = Base class for all database models
- `models.CharField` = Text field
- `models.ForeignKey` = Link to another table

```python
from django.db.models import Sum
```
**Line 4:** Imports `Sum` function for database aggregations
- Used to calculate totals (e.g., sum of all order amounts)

```python
from django.utils import timezone
```
**Line 5:** Imports timezone utilities
- `timezone.now()` = Current date/time in UTC

---

### Customer Model
```python
class Customer(models.Model):
```
**Line 7:** Defines Customer class
- `class` = Creates a new type/blueprint
- `models.Model` = Inherits from Django's Model (gives database functionality)
- This becomes a database table named `customers_customer`

```python
    customer_id = models.CharField(max_length=64, unique=True)
```
**Line 8:** Customer ID field
- `models.CharField` = Text field (like VARCHAR in SQL)
- `max_length=64` = Maximum 64 characters allowed
- `unique=True` = No two customers can have same ID
- Creates database column: `customer_id VARCHAR(64) UNIQUE`

```python
    name = models.CharField(max_length=200)
```
**Line 9:** Customer name field
- Simple text field, max 200 characters
- Required by default (can add `blank=True` to make optional)

```python
    email = models.EmailField()
```
**Line 10:** Email field
- `EmailField` = Special CharField that validates email format
- Automatically checks for valid email (has @, domain, etc.)

```python
    phone = models.CharField(max_length=15)
```
**Line 11:** Phone number field
- Text field for phone numbers
- Could use `PhoneNumberField` from `phonenumbers` library for better validation

```python
    created_at = models.DateTimeField(default=timezone.now)
```
**Line 12:** Timestamp field
- `DateTimeField` = Stores date and time
- `default=timezone.now` = Automatically sets to current time when created
- Note: No parentheses `()` - passes function, not result

```python
    def __str__(self):
        return self.name
```
**Lines 14-15:** String representation method
- `__str__` = Special method called when converting object to string
- `self` = The instance (the specific customer object)
- `self.name` = Accesses the name attribute
- When you do `print(customer)` or `{{ customer }}` in template, shows name instead of "Customer object"

---

### Order Model
```python
class Order(models.Model):
```
**Line 17:** Order class definition

```python
    STATUS_CHOICES = [
        ('placed', 'Placed'),
        ('confirmed', 'Confirmed'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
```
**Lines 18-24:** Status choices definition
- `STATUS_CHOICES` = List of tuples
- Each tuple: `('database_value', 'human_readable')`
- `'placed'` = Stored in database
- `'Placed'` = Shown to users
- This prevents typos and ensures consistency

```python
    order_id = models.CharField(max_length=64, unique=True)
```
**Line 26:** Order ID field (same as customer_id)

```python
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
```
**Line 27:** Foreign key to Customer
- `ForeignKey` = Creates relationship to Customer table
- `Customer` = The model to link to
- `on_delete=models.CASCADE` = If customer deleted, delete all their orders
- `related_name='orders'` = Access orders via `customer.orders` (instead of `customer.order_set`)
- Creates database column: `customer_id INTEGER FOREIGN KEY`

```python
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
```
**Line 28:** Money field
- `DecimalField` = For precise decimal numbers
- `max_digits=10` = Total digits (e.g., 12345678.90 = 10 digits)
- `decimal_places=2` = 2 decimal places (cents)
- Can store up to $99,999,999.99

```python
    created_at = models.DateTimeField(default=timezone.now)
```
**Line 29:** Creation timestamp

```python
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='placed')
```
**Line 30:** Status field
- `choices=STATUS_CHOICES` = Limits values to choices defined above
- `default='placed'` = Default value if not specified
- In admin/form, shows dropdown with choices

```python
    def __str__(self):
        return self.order_id
```
**Lines 32-33:** String representation (shows order_id)

---

### Payment Model
```python
class Payment(models.Model):
```
**Line 35:** Payment class

```python
    METHOD_CHOICES = [
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('bank_transfer', 'Bank Transfer'),
        ('cash', 'Cash'),
        ('upi', 'UPI'),
        ('other', 'Other'),
    ]
```
**Lines 36-43:** Payment method choices

```python
    payment_id = models.CharField(max_length=64, unique=True)
```
**Line 45:** Payment ID

```python
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
```
**Line 46:** Links to Order
- If order deleted, payments deleted too
- Access via `order.payments`

```python
    amount = models.DecimalField(max_digits=10, decimal_places=2)
```    
**Line 47:** Payment amount

```python
    method = models.CharField(max_length=50, choices=METHOD_CHOICES)
```
**Line 48:** Payment method with choices

```python
    success = models.BooleanField(default=True)
```
**Line 49:** Success flag
- `BooleanField` = True/False
- `default=True` = Assumes payment succeeded unless specified

```python
    created_at = models.DateTimeField(default=timezone.now)
```
**Line 50:** Timestamp

---

### CreditProfile Model
```python
class CreditProfile(models.Model):
```
**Line 55:** Credit profile class

```python
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='credit_profile')
```
**Line 56:** One-to-one relationship
- `OneToOneField` = Each customer has exactly one profile
- Different from ForeignKey (which allows many)
- Access via `customer.credit_profile` (not `customer.credit_profile_set`)

```python
    total_spent = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
```
**Line 57:** Total amount customer has spent
- `max_digits=12` = Larger for totals (up to $9,999,999,999.99)
- `default=0.00` = Starts at zero

```python
    total_orders = models.PositiveIntegerField(default=0)
```
**Line 58:** Count of orders
- `PositiveIntegerField` = Only positive numbers (0, 1, 2, ...)
- Can't be negative

```python
    avg_order_value = models.DecimalField(max_digits=12, decimal_places=2, default=0.00) 
```
**Line 59:** Average order value
- Calculated: `total_spent / total_orders`

```python
    total_paid = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
```
**Line 60:** Total amount paid

```python
    outstanding_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
```
**Line 61:** Amount still owed
- Calculated: `total_spent - total_paid`

```python
    credit_score = models.PositiveIntegerField(default=0)
```
**Line 62:** Credit score (300-850 range)

```python
    risk_level = models.CharField(max_length=20, default='Unknown')
```
**Line 63:** Risk level (Low/Medium/High)

```python
    last_updated = models.DateTimeField(auto_now=True)
```
**Line 64:** Last update timestamp
- `auto_now=True` = Automatically updates every time object is saved

```python
    def __str__(self):
        return f"{self.customer.name} - Score Data"
```
**Lines 66-67:** String representation
- `f"..."` = f-string (formatted string)
- `{self.customer.name}` = Inserts customer name
- Result: "John Doe - Score Data"

---

### update_credit_profile Function
```python
def update_credit_profile(customer):
```
**Line 69:** Function to calculate and update credit profile
- `def` = Defines a function
- `customer` = Parameter (the customer object to update)

```python
    orders = customer.orders.all()
```
**Line 70:** Gets all orders for this customer
- `customer.orders` = Uses `related_name='orders'` from Order model
- `.all()` = Gets all related orders (returns QuerySet)

```python
    total_orders = orders.count()
```
**Line 71:** Counts number of orders
- `.count()` = Returns integer count

```python
    totals = orders.aggregate(total_spent=Sum('total_amount'))
```
**Line 72:** Calculates sum of all order amounts
- `.aggregate()` = Performs database aggregation
- `Sum('total_amount')` = Sums the `total_amount` field
- Returns dictionary: `{'total_spent': Decimal('500.00')}`

```python
    total_spent = totals['total_spent'] or Decimal('0.00')
```
**Line 73:** Gets total from dictionary
- `totals['total_spent']` = Gets value from dictionary
- `or Decimal('0.00')` = If None/empty, use 0.00
- Prevents errors if no orders exist

```python
    payments_success = Payment.objects.filter(order__customer=customer, success=True)
```
**Line 75:** Gets successful payments
- `Payment.objects.filter()` = Filters payments
- `order__customer=customer` = Double underscore = follows relationship
  - `order` = Payment's order field
  - `customer` = Order's customer field
  - Means: "payments where the order's customer is this customer"
- `success=True` = Only successful payments

```python
    payments_failed = Payment.objects.filter(order__customer=customer, success=False)
```
**Line 76:** Gets failed payments (same logic, `success=False`)

```python
    payments_totals = payments_success.aggregate(total_paid=Sum('amount'))
```
**Line 77:** Sums successful payment amounts

```python
    total_paid = payments_totals['total_paid'] or Decimal('0.00')
```
**Line 78:** Gets total paid (or 0.00 if none)

```python
    avg_order_value = (total_spent / total_orders) if total_orders else Decimal('0.00')
```
**Line 80:** Calculates average
- `(total_spent / total_orders)` = Division
- `if total_orders` = Checks if not zero (to avoid division by zero)
- `else Decimal('0.00')` = If zero orders, return 0.00
- This is a ternary operator (one-line if/else)

```python
    outstanding_balance = total_spent - total_paid
```
**Line 81:** Calculates what's still owed

```python
    if outstanding_balance < Decimal('0.00'):
        outstanding_balance = Decimal('0.00')
```
**Lines 82-83:** Prevents negative balance
- If overpaid, set to 0.00 (can't owe negative amount)

```python
    credit_score = 650
```
**Line 85:** Starting credit score (base score)

```python
    utilization_ratio = Decimal('0.00')
```
**Line 86:** Initialize utilization ratio (debt/total ratio)

```python
    if total_spent > 0:
        utilization_ratio = outstanding_balance / total_spent
```
**Lines 87-88:** Calculates utilization
- Only if customer has spent money
- Ratio: how much of total is still owed
- Example: $50 owed / $100 spent = 0.5 (50% utilization)

```python
    if utilization_ratio <= Decimal('0.20'):
        credit_score += 150
```
**Lines 90-91:** Low utilization = good credit
- If 20% or less utilization, add 150 points
- `+=` = Add and assign (same as `credit_score = credit_score + 150`)

```python
    elif utilization_ratio <= Decimal('0.50'):
        credit_score += 75
```
**Lines 92-93:** Medium utilization = moderate boost

```python
    else:
        credit_score -= min(int(utilization_ratio * Decimal('200')), 150)
```
**Lines 94-95:** High utilization = penalty
- `utilization_ratio * Decimal('200')` = Multiply by 200
- `int(...)` = Convert to integer
- `min(..., 150)` = Maximum penalty of 150 points
- `-=` = Subtract and assign

```python
    credit_score += min(total_orders * 10, 50)
```
**Line 97:** Reward for more orders
- Each order adds 10 points
- Maximum bonus: 50 points (5+ orders)

```python
    credit_score -= payments_failed.count() * 50
```
**Line 98:** Penalty for failed payments
- Each failed payment subtracts 50 points
- `.count()` = Number of failed payments

```python
    credit_score = max(300, min(850, int(credit_score)))
```
**Line 99:** Clamps score to valid range
- `int(credit_score)` = Convert to integer
- `min(..., 850)` = Maximum 850
- `max(300, ...)` = Minimum 300
- Ensures score is always between 300-850

```python
    if credit_score >= 750:
        risk_level = 'Low'
```
**Lines 101-102:** High score = low risk

```python
    elif credit_score >= 600:
        risk_level = 'Medium'
```
**Lines 103-104:** Medium score = medium risk

```python
    else:
        risk_level = 'High'
```
**Lines 105-106:** Low score = high risk

```python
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
```
**Lines 108-118:** Updates or creates profile
- `.update_or_create()` = Django method
- `customer=customer` = Lookup field (find by customer)
- `defaults={...}` = Values to set
- If profile exists: updates it
- If not: creates new one

---

## 📁 File: `customers/forms.py`

### CustomerForm
```python
from django import forms
from .models import Customer, Order, Payment
```
**Lines 1-2:** Imports
- `forms` = Django forms module
- `.models` = Imports from same app (the `.` means current directory)

```python
class CustomerForm(forms.ModelForm):
```
**Line 4:** Form class
- `forms.ModelForm` = Form based on a model
- Automatically creates fields from model

```python
    class Meta:
```
**Line 5:** Meta class (configuration)
- `Meta` = Special class for configuration
- Not a regular field, just settings

```python
        model = Customer
```
**Line 6:** Which model this form is for

```python
        fields = ['customer_id', 'name', 'email', 'phone']
```
**Line 7:** Which fields to include
- List of field names
- Only these fields will be in the form

```python
        widgets = {
            'customer_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., C-1001'}),
```
**Lines 8-11:** Customize field appearance
- `widgets` = How fields render in HTML
- `forms.TextInput` = Standard text input
- `attrs` = HTML attributes
- `'class': 'form-control'` = Bootstrap CSS class
- `'placeholder'` = Hint text in input

```python
        labels = {
            'customer_id': 'Customer ID',
```
**Lines 15-18:** Custom labels
- Changes what text appears next to field
- Default would be "Customer id" (capitalizes field name)

```python
    def clean_customer_id(self):
```
**Line 20:** Custom validation method
- `clean_*` = Django calls this for field validation
- `*` = Field name
- Runs after initial validation

```python
        customer_id = self.cleaned_data.get('customer_id')
```
**Line 21:** Gets cleaned value
- `self.cleaned_data` = Dictionary of validated data
- `.get('customer_id')` = Gets value (or None)

```python
        if not customer_id:
            raise forms.ValidationError("Customer ID is required.")
```
**Lines 22-23:** Checks if empty
- `if not` = If empty/None/False
- `raise forms.ValidationError` = Shows error to user
- Message appears next to field

```python
        if not self.instance.pk:
```
**Line 24:** Checks if new record
- `self.instance` = The model instance (Customer object)
- `pk` = Primary key (ID)
- If no pk, it's a new record (not editing existing)

```python
            if Customer.objects.filter(customer_id=customer_id).exists():
                raise forms.ValidationError("A customer with this ID already exists.")
```
**Lines 25-26:** Checks for duplicates
- `.filter()` = Finds matching records
- `.exists()` = Returns True if any found
- If duplicate, shows error

```python
        return customer_id
```
**Line 27:** Returns cleaned value
- Must return the value (even if unchanged)

```python
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise forms.ValidationError("Email is required.")
        return email.lower()
```
**Lines 29-33:** Email validation
- Gets email value
- Checks if empty
- `.lower()` = Converts to lowercase (normalization)
- Returns lowercase email

---

## 📁 File: `customers/views_frontend.py`

### Imports
```python
from django.shortcuts import render, redirect, get_object_or_404
```
**Line 1:** View utilities
- `render` = Renders template with context
- `redirect` = Redirects to another URL
- `get_object_or_404` = Gets object or shows 404 error

```python
from django.contrib.auth import login, logout, authenticate
```
**Line 2:** Authentication functions
- `login` = Logs user in (creates session)
- `logout` = Logs user out (destroys session)
- `authenticate` = Checks credentials

```python
from django.contrib.auth.decorators import login_required
```
**Line 3:** Decorator
- `@login_required` = Requires login to access view
- If not logged in, redirects to login page

```python
from django.contrib import messages
```
**Line 4:** Messages framework
- Flash messages (temporary notifications)
- Success, error, warning, info messages

```python
from django.http import HttpResponseNotFound, HttpResponseServerError
```
**Line 5:** HTTP response classes
- For error pages

```python
from django.db import transaction
```
**Line 6:** Database transactions
- Ensures all-or-nothing operations
- If error occurs, rolls back changes

---

### home View
```python
def home(request):
```
**Line 11:** Home page view
- `def` = Function definition
- `request` = HTTP request object
- Contains: user, method, POST data, GET data, session, etc.

```python
    visit_count = request.session.get('visit_count', 0)
```
**Line 13:** Gets visit count from session
- `request.session` = Dictionary-like session storage
- `.get('visit_count', 0)` = Gets value or 0 if not exists
- Session = Server-side storage (like cookie, but stored on server)

```python
    request.session['visit_count'] = visit_count + 1
```
**Line 14:** Increments and saves
- `['visit_count']` = Sets session value
- `visit_count + 1` = Adds 1
- Automatically saved when response sent

```python
    theme = request.COOKIES.get('theme', 'light')
```
**Line 17:** Gets cookie value
- `request.COOKIES` = Dictionary of cookies
- `.get('theme', 'light')` = Gets theme or 'light' default
- Cookie = Client-side storage (stored in browser)

```python
    context = {
        'visit_count': request.session.get('visit_count', 0),
        'theme': theme,
        'user': request.user,
    }
```
**Lines 19-23:** Context dictionary
- Data to pass to template
- `request.user` = Current user (or AnonymousUser if not logged in)

```python
    return render(request, 'customers/home.html', context)
```
**Line 24:** Renders template
- `render()` = Combines template with context
- `'customers/home.html'` = Template path
- `context` = Data for template
- Returns HttpResponse

---

### customers_list View
```python
@login_required
def customers_list(request):
```
**Line 27:** Decorator + function
- `@login_required` = Must be logged in
- If not, redirects to `/login/`

```python
    customers = Customer.objects.all().order_by('-created_at')
```
**Line 28:** Gets all customers
- `Customer.objects` = Manager for Customer model
- `.all()` = Gets all records
- `.order_by('-created_at')` = Sorts by creation date
- `-` = Descending (newest first)

```python
    return render(request, 'customers/customers.html', {'customers': customers})
```
**Line 29:** Renders template with customers list

---

### customer_create View
```python
@login_required
def customer_create(request):
```
**Line 32:** Create customer view

```python
    if request.method == 'POST':
```
**Line 33:** Checks if form submitted
- `request.method` = HTTP method ('GET', 'POST', etc.)
- 'POST' = Form submission
- 'GET' = Just viewing page

```python
        form = CustomerForm(request.POST)
```
**Line 34:** Creates form with POST data
- `CustomerForm()` = Form instance
- `request.POST` = Dictionary of form data

```python
        if form.is_valid():
```
**Line 35:** Validates form
- Checks all validation rules
- Returns True if valid, False if errors

```python
            customer = form.save()
```
**Line 36:** Saves to database
- Creates new Customer record
- Returns Customer object

```python
            update_credit_profile(customer)
```
**Line 37:** Updates credit profile
- Calls our function to calculate credit metrics

```python
            messages.success(request, f'Customer {customer.name} created successfully!')
```
**Line 38:** Adds success message
- `messages.success()` = Adds success message
- `f'...'` = f-string (formatted string)
- `{customer.name}` = Inserts customer name
- Message shown on next page

```python
            return redirect('customers_list')
```
**Line 39:** Redirects to customers list
- `redirect()` = Sends HTTP redirect response
- `'customers_list'` = URL name (from urls.py)

```python
    else:
        form = CustomerForm()
```
**Lines 40-41:** If GET request
- Shows empty form
- `CustomerForm()` = No data = empty form

```python
    return render(request, 'customers/customer_form.html', {'form': form, 'title': 'Create Customer'})
```
**Line 42:** Renders form template
- Passes form and title to template

---

### customer_edit View
```python
@login_required
def customer_edit(request, pk):
```
**Line 45:** Edit view
- `pk` = Primary key (ID) from URL

```python
    customer = get_object_or_404(Customer, pk=pk)
```
**Line 46:** Gets customer or 404
- `get_object_or_404()` = Gets object or raises Http404
- `Customer` = Model to query
- `pk=pk` = Filter by primary key
- If not found, shows 404 page

```python
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
```
**Line 48:** Creates form with existing data
- `instance=customer` = Pre-fills form with customer data
- Updates existing record instead of creating new

```python
            customer = form.save()
```
**Line 50:** Saves changes
- Updates existing record

---

### user_login View
```python
def user_login(request):
```
**Line 165:** Login view (no @login_required - everyone can access)

```python
    if request.user.is_authenticated:
        return redirect('home')
```
**Lines 166-167:** If already logged in, go home
- `request.user` = Current user
- `.is_authenticated` = True if logged in

```python
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
```
**Lines 169-171:** Gets credentials from form
- `.get()` = Gets value or None

```python
        user = authenticate(request, username=username, password=password)
```
**Line 172:** Validates credentials
- Checks username/password against database
- Returns User object if valid, None if invalid

```python
        if user is not None:
            login(request, user)
```
**Lines 173-174:** If valid, log in
- `login()` = Creates session
- User is now logged in

```python
            request.session['last_login'] = str(request.user.last_login)
```
**Line 176:** Stores last login in session
- `str()` = Converts to string
- `request.user.last_login` = User's last login time

```python
            messages.success(request, f'Welcome back, {user.username}!')
```
**Line 177:** Welcome message

```python
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
```
**Lines 178-179:** Redirects
- `request.GET.get('next')` = Gets 'next' parameter from URL
- If user tried to access protected page, redirects there
- Otherwise goes to 'home'

```python
        else:
            messages.error(request, 'Invalid username or password.')
```
**Lines 180-181:** If invalid, show error

```python
    return render(request, 'customers/login.html')
```
**Line 182:** Renders login form

---

This continues for all other views following the same patterns!

---

## Key Concepts Explained

### Decorators
```python
@login_required
def my_view(request):
    ...
```
- `@` = Decorator syntax
- `@login_required` = Wraps function
- Before function runs, checks if logged in
- If not, redirects to login

### QuerySets
```python
Customer.objects.all()           # All customers
Customer.objects.filter(name='John')  # Filtered
Customer.objects.get(pk=1)        # One specific
Customer.objects.create(...)      # Create new
```
- `.objects` = Manager (interface to database)
- Methods return QuerySets (lazy - not executed until needed)
- Can chain: `.filter().order_by().all()`

### Template Tags
```python
{% if user.is_authenticated %}    # If statement
    Welcome, {{ user.username }}!
{% endif %}

{% for customer in customers %}   # Loop
    {{ customer.name }}
{% endfor %}

{% url 'home' %}                 # Generate URL
```
- `{% %}` = Template tags (logic)
- `{{ }}` = Variables (output)
- `|filter` = Filters (transform output)

---

This is the foundation! Every line serves a purpose in building the web application.

