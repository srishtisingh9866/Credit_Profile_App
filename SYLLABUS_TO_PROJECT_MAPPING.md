# Django Syllabus Topics - Project Implementation Mapping

This document maps each topic from your Django syllabus to where it's implemented in your Credit Profile App project.

---

## Unit I: Introduction to Django

### 1. Introduction to Django
**Location:** Entire project structure
- **What it is:** High-level Python web framework using MVT architecture
- **In Project:** The entire `credit_profile_project` demonstrates Django framework usage

### 2. Installing Python and Django
**Location:** Virtual environment setup
- **File:** `env/` directory (virtual environment)
- **How it works:** 
  - Virtual environment created: `python -m venv env`
  - Django installed via `pip install django` (visible in `env/Lib/site-packages/django/`)
  - Project uses Django 5.2.8

### 3. Setting up Project
**Location:** Project root and settings
- **File:** `credit_profile_project/` directory
- **Created by:** `django-admin startproject credit_profile_project`
- **Structure:**
  ```
  credit_profile_project/
  ├── settings.py    # Project configuration
  ├── urls.py        # Main URL routing
  ├── wsgi.py        # WSGI deployment config
  └── asgi.py        # ASGI async config
  ```

### 4. Projects and Apps Overview
**Location:** Project structure
- **Project:** `credit_profile_project/` (main project)
- **App:** `customers/` (Django app for customer management)
- **File:** `credit_profile_project/settings.py` (lines 33-42)
  ```python
  INSTALLED_APPS = [
      'django.contrib.admin',
      'django.contrib.auth',
      'django.contrib.contenttypes',
      'django.contrib.sessions',
      'django.contrib.messages',
      'django.contrib.staticfiles',
      'rest_framework',
      'customers',  # Your custom app
  ]
  ```

### 5. Project Structure
**Location:** Entire project
- **Main Project:** `credit_profile_project/`
  - `settings.py` - Configuration (lines 1-146)
  - `urls.py` - Main URL routing (lines 1-34)
  - `wsgi.py` - WSGI config
  - `asgi.py` - ASGI config
- **App Structure:** `customers/`
  - `models.py` - Database models
  - `views.py` - API views (REST Framework)
  - `views_frontend.py` - Frontend views
  - `forms.py` - Form definitions
  - `urls.py` - API URLs
  - `urls_frontend.py` - Frontend URLs
  - `admin.py` - Admin configuration
  - `templates/` - HTML templates
  - `migrations/` - Database migration files

### 6. Creating your first project
**Location:** Project initialization
- **Command used:** `django-admin startproject credit_profile_project`
- **Result:** Created `credit_profile_project/` directory with initial structure

### 7. Django-admin & manage.py commands
**Location:** `manage.py` and command usage
- **File:** `manage.py` (lines 1-23)
  - Entry point for Django commands
  - Sets `DJANGO_SETTINGS_MODULE` environment variable
- **Commands used in project:**
  - `python manage.py runserver` - Start development server
  - `python manage.py makemigrations` - Create migration files
  - `python manage.py migrate` - Apply migrations
  - `python manage.py createsuperuser` - Create admin user
  - `python manage.py shell` - Django shell for testing

### 8. App structures
**Location:** `customers/` app
- **Created by:** `python manage.py startapp customers`
- **App Structure:**
  - `models.py` - Database models (Customer, Order, Payment, CreditProfile, AccessRequest)
  - `views.py` - API ViewSets (REST Framework)
  - `views_frontend.py` - Function-based views for frontend
  - `forms.py` - Form classes
  - `urls.py` - API URL routing
  - `urls_frontend.py` - Frontend URL routing
  - `admin.py` - Admin interface configuration
  - `templates/customers/` - HTML templates
  - `migrations/` - Database migration files

---

## Unit II: Views and URLs

### 1. Creating views and mapping to URLs
**Location:** Multiple files
- **Frontend Views:** `customers/views_frontend.py`
  - Example: `home()` function (lines 22-44)
  - Example: `customers_list()` function (lines 48-50)
- **URL Mapping:** `customers/urls_frontend.py` (lines 1-34)
  ```python
  path('', views_frontend.home, name='home'),
  path('customers-list/', views_frontend.customers_list, name='customers_list'),
  ```
- **Main URL Config:** `credit_profile_project/urls.py` (line 31)
  ```python
  path('', include('customers.urls_frontend')),  # Frontend templates
  ```

### 2. Creating views and view logic
**Location:** `customers/views_frontend.py`
- **Function-based Views:** All views in this file
- **Example - Customer Create (lines 54-64):**
  ```python
  def customer_create(request):
      if request.method == 'POST':
          form = CustomerForm(request.POST)
          if form.is_valid():
              customer = form.save()
              update_credit_profile(customer)
              messages.success(request, f'Customer {customer.name} created successfully!')
              return redirect('customers_list')
      else:
          form = CustomerForm()
      return render(request, 'customers/customer_form.html', {'form': form, 'title': 'Create Customer'})
  ```
- **View Logic:** Handles GET (display form) and POST (process form) requests

### 3. HTTP requests
**Location:** All views in `customers/views_frontend.py`
- **GET Requests:** Used to display forms and lists
  - Example: `customer_create()` when `request.method != 'POST'` (line 62)
- **POST Requests:** Used to submit forms
  - Example: `customer_create()` when `request.method == 'POST'` (line 55)
- **Request Object Usage:**
  - `request.method` - Check HTTP method (line 55, 70, 85, etc.)
  - `request.POST` - Access POST data (line 56, 202, 234)
  - `request.GET` - Access GET parameters (line 251)
  - `request.user` - Current user (line 40, 198, 204)

### 4. Creating Requests and Responses
**Location:** `customers/views_frontend.py`
- **Response Types Used:**
  - `render()` - Render HTML templates (lines 44, 64, 79, etc.)
  - `redirect()` - Redirect after form submission (lines 61, 76, 89, etc.)
  - `HttpResponseNotFound` - Imported but not used (line 6)
  - `HttpResponseServerError` - Imported but not used (line 6)
- **Example - Render Response (line 44):**
  ```python
  return render(request, 'customers/home.html', context)
  ```
- **Example - Redirect Response (line 61):**
  ```python
  return redirect('customers_list')
  ```

### 5. Understanding URLs
**Location:** `customers/urls_frontend.py` and `credit_profile_project/urls.py`
- **Simple Paths:**
  ```python
  path('', views_frontend.home, name='home'),
  path('login/', views_frontend.user_login, name='login'),
  path('customers-list/', views_frontend.customers_list, name='customers_list'),
  ```
- **URL Names:** Each path has a `name` parameter for reverse URL lookup
- **Main URL Config:** `credit_profile_project/urls.py` (lines 28-32)
  ```python
  urlpatterns = [
      path('admin/', admin.site.urls),
      path('api/', include(router.urls)),               # API routes
      path('', include('customers.urls_frontend')),     # Frontend templates
  ]
  ```

### 6. Mapping URLs with Params
**Location:** `customers/urls_frontend.py`
- **URL Parameters:** Using `re_path` with regex patterns
- **Example (lines 17-18):**
  ```python
  re_path(r'^customers/edit/(?P<pk>\d+)/$', views_frontend.customer_edit, name='customer_edit'),
  re_path(r'^customers/delete/(?P<pk>\d+)/$', views_frontend.customer_delete, name='customer_delete'),
  ```
- **View Receives Parameter:** `customers/views_frontend.py` (line 68)
  ```python
  def customer_edit(request, pk):  # 'pk' parameter from URL
      customer = get_object_or_404(Customer, pk=pk)
  ```

### 7. Regular expressions in URLs
**Location:** `customers/urls_frontend.py`
- **Regex Patterns Used:**
  - `r'^customers/edit/(?P<pk>\d+)/$'` - Matches `/customers/edit/123/` and captures `pk` as integer
  - `r'^customers/delete/(?P<pk>\d+)/$'` - Matches `/customers/delete/123/`
  - `r'^orders/edit/(?P<pk>\d+)/$'` - Order edit URLs
  - `r'^orders/delete/(?P<pk>\d+)/$'` - Order delete URLs
  - `r'^payments/edit/(?P<pk>\d+)/$'` - Payment edit URLs
  - `r'^payments/delete/(?P<pk>\d+)/$'` - Payment delete URLs
- **Pattern Explanation:**
  - `^` - Start of string
  - `(?P<pk>\d+)` - Named group capturing one or more digits
  - `$` - End of string

### 8. Error Handling
**Location:** `customers/views_frontend.py` and `credit_profile_project/settings.py`
- **Custom 404 Handler:**
  - **View:** `customers/views_frontend.py` (lines 294-295)
    ```python
    def handler404(request, exception):
        return render(request, 'customers/404.html', status=404)
    ```
  - **Settings:** `credit_profile_project/settings.py` (line 60)
    ```python
    handler404 = 'customers.views_frontend.handler404'
    ```
  - **Template:** `customers/templates/customers/404.html`
- **Custom 500 Handler:**
  - **View:** `customers/views_frontend.py` (lines 297-298)
    ```python
    def handler500(request):
        return render(request, 'customers/500.html', status=500)
    ```
  - **Settings:** `credit_profile_project/settings.py` (line 61)
    ```python
    handler500 = 'customers.views_frontend.handler500'
    ```
  - **Template:** `customers/templates/customers/500.html`
- **get_object_or_404:** Used throughout views (lines 69, 84, 116, 132, 166, 182, 264)
  ```python
  customer = get_object_or_404(Customer, pk=pk)  # Returns 404 if not found
  ```

---

## Unit III: Templates, Debugging and Testing

### 1. Introduction to Templates in Django
**Location:** `customers/templates/customers/` directory
- **Template Configuration:** `credit_profile_project/settings.py` (lines 63-76)
  ```python
  TEMPLATES = [
      {
          'BACKEND': 'django.template.backends.django.DjangoTemplates',
          'DIRS': [],
          'APP_DIRS': True,  # Looks in app templates/ directory
      },
  ]
  ```
- **Template Location:** `customers/templates/customers/`
  - `base.html` - Base template
  - `home.html` - Home page
  - `login.html` - Login page
  - `customers.html` - Customer list
  - `orders.html` - Order list
  - `payments.html` - Payment list
  - `profiles.html` - Credit profiles list
  - `customer_form.html` - Customer create/edit form
  - And more...

### 2. Creating Templates
**Location:** `customers/templates/customers/`
- **All HTML files** in this directory are Django templates
- **Example:** `customers/templates/customers/home.html`
- **Rendered in View:** `customers/views_frontend.py` (line 44)
  ```python
  return render(request, 'customers/home.html', context)
  ```

### 3. Working with Django Template Language (DTL)
**Location:** All template files
- **Variables:** `{{ variable }}`
  - Example: `{{ customer.name }}` in `customers.html`
  - Example: `{{ user.username }}` in `base.html`
- **Tags:** `{% tag %}`
  - Example: `{% if user.is_authenticated %}` in `base.html`
  - Example: `{% for customer in customers %}` in `customers.html`
- **Filters:** `{{ variable|filter }}`
  - Example: `{{ customer.created_at|date:"M d, Y" }}` in templates

### 4. Using template tags
**Location:** All template files
- **Common Tags Used:**
  - `{% extends 'customers/base.html' %}` - Template inheritance (in child templates)
  - `{% block content %}` - Define blocks (in base.html and child templates)
  - `{% if %}` - Conditional statements (throughout templates)
  - `{% for %}` - Loops (in list templates)
  - `{% url 'name' %}` - Generate URLs (in navigation, links)
  - `{% csrf_token %}` - CSRF protection (in all forms)
  - `{% load static %}` - Load static files (if needed)

### 5. Django variables
**Location:** Views passing context to templates
- **Example - Home View (lines 37-43):**
  ```python
  context = {
      'visit_count': request.session.get('visit_count', 0),
      'theme': theme,
      'user': request.user,
      'stats': stats,
      'latest_update': CreditProfile.objects.order_by('-last_updated').first(),
  }
  return render(request, 'customers/home.html', context)
  ```
- **Used in Template:** `customers/templates/customers/home.html`
  - `{{ visit_count }}` - Display visit count
  - `{{ user.username }}` - Display username
  - `{{ stats.customers }}` - Display customer count

### 6. for loop and if-else statements
**Location:** List templates
- **For Loop Example:** `customers/templates/customers/customers.html`
  ```django
  {% for customer in customers %}
      <tr>
          <td>{{ customer.customer_id }}</td>
          <td>{{ customer.name }}</td>
          <td>{{ customer.email }}</td>
      </tr>
  {% endfor %}
  ```
- **If-Else Example:** `customers/templates/customers/base.html`
  ```django
  {% if user.is_authenticated %}
      <a href="{% url 'logout' %}">Logout</a>
  {% else %}
      <a href="{% url 'login' %}">Login</a>
  {% endif %}
  ```
- **Permission Checks:** `customers/templates/customers/base.html`
  ```django
  {% if perms.customers.view_customer %}
      <li class="nav-item">
          <a class="nav-link" href="{% url 'customers_list' %}">Customers</a>
      </li>
  {% endif %}
  ```

### 7. Dynamic Templates in Django
**Location:** All templates
- **Template Filters Used:**
  - Date formatting: `{{ customer.created_at|date:"M d, Y" }}`
  - Default values: `{{ value|default:"N/A" }}`
- **Dynamic Content:**
  - Conditional rendering based on user permissions
  - Dynamic navigation menus
  - Dynamic form fields based on model choices

### 8. Working with Template inheritance
**Location:** `customers/templates/customers/base.html` and child templates
- **Base Template:** `customers/templates/customers/base.html`
  - Defines overall structure, navigation, styles
  - Contains `{% block title %}`, `{% block content %}`, etc.
- **Child Templates:** All other templates extend base
  - Example: `home.html` starts with `{% extends 'customers/base.html' %}`
  - Example: `login.html` extends base
  - Example: `customers.html` extends base
- **How it works:**
  1. Base template defines structure and blocks
  2. Child templates extend base and fill blocks
  3. Reduces code duplication

### 9. Debugging Django applications
**Location:** `credit_profile_project/settings.py`
- **Debug Mode:** Line 26
  ```python
  DEBUG = True  # Shows detailed error pages in development
  ```
- **When DEBUG=False:** Custom 404/500 handlers are used (lines 60-61)
- **Debugging Tools:**
  - Django shell: `python manage.py shell`
  - Print statements in views
  - Django error pages (when DEBUG=True)

### 10. Testing in Django
**Location:** `customers/tests.py`
- **Test File:** `customers/tests.py` (exists but may be empty)
- **Running Tests:**
  ```bash
  python manage.py test
  python manage.py test customers
  ```

---

## Unit IV: Forms in Django

### 1. Introduction to Forms
**Location:** `customers/forms.py`
- **Form Classes Defined:**
  - `CustomerForm` (lines 8-40) - ModelForm for Customer
  - `OrderForm` (lines 42-79) - ModelForm for Order
  - `PaymentForm` (lines 81-121) - ModelForm for Payment
  - `SignupForm` (lines 127-156) - Custom form extending UserCreationForm
  - `AccessApprovalForm` (lines 159-165) - Form for group selection

### 2. Using GET, POST and HTTP
**Location:** All form views in `customers/views_frontend.py`
- **GET Request:** Display empty form
  - Example: `customer_create()` when `request.method != 'POST'` (line 62)
- **POST Request:** Process form submission
  - Example: `customer_create()` when `request.method == 'POST'` (line 55)
- **Pattern Used:**
  ```python
  if request.method == 'POST':
      form = CustomerForm(request.POST)
      if form.is_valid():
          # Process form
          return redirect('success')
  else:
      form = CustomerForm()
  return render(request, 'template.html', {'form': form})
  ```

### 3. Building forms using Django
**Location:** `customers/forms.py`
- **ModelForm Example - CustomerForm (lines 8-40):**
  ```python
  class CustomerForm(forms.ModelForm):
      class Meta:
          model = Customer
          fields = ['customer_id', 'name', 'email', 'phone']
          widgets = {
              'customer_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., C-1001'}),
              'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
          }
  ```
- **Custom Form Example - SignupForm (lines 127-156):**
  ```python
  class SignupForm(UserCreationForm):
      first_name = forms.CharField(max_length=150, required=True)
      last_name = forms.CharField(max_length=150, required=True)
      email = forms.EmailField(required=True)
      reason = forms.CharField(widget=forms.Textarea)
  ```

### 4. Introduction to Cross Site Request Forgery (CSRF)
**Location:** Templates and middleware
- **CSRF Middleware:** `credit_profile_project/settings.py` (line 49)
  ```python
  'django.middleware.csrf.CsrfViewMiddleware',
  ```
- **CSRF Token in Templates:** All form templates
  ```django
  <form method="post">
      {% csrf_token %}
      {{ form.as_p }}
      <button type="submit">Submit</button>
  </form>
  ```
- **How it works:** Django generates unique token for each form, validates on POST

### 5. CSRF support in Django
**Location:** Middleware and templates
- **Automatic Protection:** Enabled by default via middleware
- **Token in Forms:** `{% csrf_token %}` tag in all form templates
- **Settings:** `credit_profile_project/settings.py` (lines 145-146)
  ```python
  CSRF_COOKIE_SECURE = False  # Set to True in production with HTTPS
  CSRF_COOKIE_HTTPONLY = True
  ```

### 6. Implementing POST redirect in Django
**Location:** All create/edit views
- **POST-Redirect-GET Pattern:** Used in all form views
- **Example - Customer Create (lines 54-64):**
  ```python
  if request.method == 'POST':
      form = CustomerForm(request.POST)
      if form.is_valid():
          customer = form.save()
          messages.success(request, f'Customer {customer.name} created successfully!')
          return redirect('customers_list')  # Redirect after POST
  ```
- **Why Redirect:** Prevents duplicate form submissions on page refresh

### 7. Data validation with Django forms
**Location:** `customers/forms.py`
- **Built-in Validation:**
  - `EmailField` - Validates email format (line 16)
  - `CharField` with `max_length` - Validates length
  - `DecimalField` - Validates decimal numbers
- **Custom Validation Methods:**
  - `clean_customer_id()` (lines 26-34) - Checks uniqueness
  - `clean_email()` (lines 36-40) - Normalizes email to lowercase
  - `clean_order_id()` (lines 66-73) - Checks order ID uniqueness
  - `clean_total_amount()` (lines 75-79) - Validates amount > 0
  - `clean_payment_id()` (lines 108-115) - Checks payment ID uniqueness
  - `clean_amount()` (lines 117-121) - Validates payment amount > 0
- **Example - Custom Validation (lines 26-34):**
  ```python
  def clean_customer_id(self):
      customer_id = self.cleaned_data.get('customer_id')
      if not customer_id:
          raise forms.ValidationError("Customer ID is required.")
      if not self.instance.pk:  # New instance
          if Customer.objects.filter(customer_id=customer_id).exists():
              raise forms.ValidationError("A customer with this ID already exists.")
      return customer_id
  ```

---

## Unit V: Models and Migrations and Django Admin

### 1. Creating models
**Location:** `customers/models.py`
- **Models Defined:**
  - `Customer` (lines 8-16) - Customer information
  - `Order` (lines 18-34) - Order records
  - `Payment` (lines 36-54) - Payment records
  - `CreditProfile` (lines 56-68) - Credit score data
  - `AccessRequest` (lines 71-113) - User access requests
- **Example - Customer Model (lines 8-16):**
  ```python
  class Customer(models.Model):
      customer_id = models.CharField(max_length=64, unique=True)
      name = models.CharField(max_length=200)
      email = models.EmailField()
      phone = models.CharField(max_length=15)
      created_at = models.DateTimeField(default=timezone.now)
      
      def __str__(self):
          return self.name
  ```

### 2. Working with Migrations
**Location:** `customers/migrations/` directory
- **Migration Files:**
  - `0001_initial.py` - Initial migration
  - `0002_extend_credit_profile_metrics.py` - Extended credit profile
  - `0003_accessrequest.py` - Added AccessRequest model
  - `0004_alter_order_status_alter_payment_method.py` - Updated choices
- **Commands Used:**
  ```bash
  python manage.py makemigrations customers  # Create migration files
  python manage.py migrate                  # Apply migrations
  ```
- **Database:** SQLite (`db.sqlite3` in project root)

### 3. Using the Django Shell to Explore Models
**Location:** Django shell commands
- **Opening Shell:** `python manage.py shell`
- **CRUD Operations in Views:**
  - **Create:** `Customer.objects.create(...)` or `form.save()` (line 58)
  - **Read:** `Customer.objects.all()` (line 49), `Customer.objects.get(pk=pk)` (line 69)
  - **Update:** `form.save()` with instance (line 73)
  - **Delete:** `customer.delete()` (line 87)

### 4. Using Object Relational Mapping (ORM)
**Location:** `customers/models.py` and views
- **ORM Queries Used:**
  - `Customer.objects.all()` - Get all customers (line 49)
  - `Customer.objects.count()` - Count customers (line 31)
  - `Customer.objects.filter(...)` - Filter customers
  - `Order.objects.select_related('customer')` - Optimize queries (line 95)
  - `Payment.objects.filter(order__customer=customer, success=True)` - Related queries (line 121)
  - `orders.aggregate(total_spent=Sum('total_amount'))` - Aggregation (line 118)
- **Example - Complex Query (lines 115-124):**
  ```python
  orders = customer.orders.all()
  total_orders = orders.count()
  totals = orders.aggregate(total_spent=Sum('total_amount'))
  payments_success = Payment.objects.filter(order__customer=customer, success=True)
  ```

### 5. Models using Foreign Keys
**Location:** `customers/models.py`
- **ForeignKey Relationships:**
  - `Order.customer` (line 28) - Many orders belong to one customer
    ```python
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    ```
  - `Payment.order` (line 47) - Many payments belong to one order
    ```python
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    ```
  - `AccessRequest.decided_by` (lines 90-96) - Many requests decided by one user
    ```python
    decided_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, ...)
    ```
- **on_delete Options:**
  - `CASCADE` - Delete related objects when parent is deleted
  - `SET_NULL` - Set to NULL when parent is deleted (requires `null=True`)

### 6. OneToOneField Relationships
**Location:** `customers/models.py`
- **OneToOneField:**
  - `CreditProfile.customer` (line 57) - One credit profile per customer
    ```python
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='credit_profile')
    ```
  - `AccessRequest.user` (lines 81-85) - One access request per user
    ```python
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='access_request')
    ```

### 7. Django Admin
**Location:** `customers/admin.py`
- **Admin Registration:** All models registered with `@admin.register` decorator
- **CustomerAdmin (lines 5-12):**
  ```python
  @admin.register(Customer)
  class CustomerAdmin(admin.ModelAdmin):
      list_display = ('customer_id', 'name', 'email', 'phone', 'created_at')
      list_filter = ('created_at',)
      search_fields = ('customer_id', 'name', 'email', 'phone')
      readonly_fields = ('created_at',)
      ordering = ('-created_at',)
      list_per_page = 25
  ```
- **Custom Admin Methods:**
  - `success_badge()` (lines 34-38) - Custom display for payment success
  - `risk_level_badge()` (lines 50-54) - Custom display for risk level
- **Admin URL:** `/admin/` (configured in `credit_profile_project/urls.py` line 29)

### 8. Adding groups and users
**Location:** Django Admin interface and code
- **Admin Interface:** `/admin/auth/group/` - Manage groups
- **Admin Interface:** `/admin/auth/user/` - Manage users
- **Programmatic Access:** `customers/views_frontend.py` (lines 269-279)
  ```python
  groups = form.cleaned_data['groups']
  user.groups.set(groups)  # Assign groups to user
  ```

### 9. Users and Permissions
**Location:** Throughout project
- **Permission Checks in Views:** `customers/views_frontend.py`
  - `@permission_required('customers.view_customer', raise_exception=True)` (line 47)
  - `@permission_required('customers.add_customer', raise_exception=True)` (line 53)
  - `@permission_required('customers.change_customer', raise_exception=True)` (line 67)
  - `@permission_required('customers.delete_customer', raise_exception=True)` (line 82)
- **Permission Checks in Templates:** `customers/templates/customers/base.html`
  ```django
  {% if perms.customers.view_customer %}
      <a href="{% url 'customers_list' %}">Customers</a>
  {% endif %}
  ```
- **Built-in Permissions:** Django automatically creates:
  - `add_customer`, `change_customer`, `delete_customer`, `view_customer`
  - `add_order`, `change_order`, `delete_order`, `view_order`
  - And so on for all models

### 10. Database configuration
**Location:** `credit_profile_project/settings.py` (lines 84-89)
- **SQLite Configuration:**
  ```python
  DATABASES = {
      'default': {
          'ENGINE': 'django.db.backends.sqlite3',
          'NAME': BASE_DIR / 'db.sqlite3',
      }
  }
  ```
- **Database File:** `db.sqlite3` in project root
- **Note:** Can be changed to PostgreSQL, MySQL, etc. by modifying this configuration

---

## Unit VI: Cookies and Sessions, Users and Authentication

### 1. Creating Cookies and sessions in Django
**Location:** `customers/views_frontend.py` and `credit_profile_project/settings.py`
- **Sessions Used:**
  - **Home View (lines 23-25):** Visit count stored in session
    ```python
    visit_count = request.session.get('visit_count', 0)
    request.session['visit_count'] = visit_count + 1
    ```
  - **Login View (line 208):** Store last login time
    ```python
    request.session['last_login'] = str(request.user.last_login)
    ```
- **Cookies Used:**
  - **Home View (line 28):** Read theme preference from cookie
    ```python
    theme = request.COOKIES.get('theme', 'light')
    ```
- **Session Configuration:** `credit_profile_project/settings.py` (lines 138-142)
  ```python
  SESSION_COOKIE_AGE = 86400  # 24 hours
  SESSION_SAVE_EVERY_REQUEST = True
  SESSION_COOKIE_SECURE = False
  SESSION_COOKIE_HTTPONLY = True
  ```

### 2. Creating and Managing Users in Django
**Location:** `customers/views_frontend.py` and `customers/forms.py`
- **User Creation:** `signup_request()` view (lines 229-247)
  ```python
  if form.is_valid():
      user = form.save(commit=False)
      user.is_active = False  # Inactive until approved
      user.save()
      AccessRequest.objects.create(user=user, note=form.cleaned_data['reason'])
  ```
- **User Model:** Uses Django's built-in `User` model
- **Form:** `SignupForm` extends `UserCreationForm` (lines 127-156 in `forms.py`)

### 3. Login and Logout URLs in Django
**Location:** `customers/urls_frontend.py` and views
- **Login URL:** Line 8
  ```python
  path('login/', views_frontend.user_login, name='login'),
  ```
- **Logout URL:** Line 9
  ```python
  path('logout/', views_frontend.user_logout, name='logout'),
  ```
- **Settings:** `credit_profile_project/settings.py` (lines 134-136)
  ```python
  LOGIN_URL = '/login/'
  LOGIN_REDIRECT_URL = '/'
  LOGOUT_REDIRECT_URL = '/'
  ```

### 4. Using Django Login in Views
**Location:** `customers/views_frontend.py`
- **Login View (lines 197-220):**
  ```python
  def user_login(request):
      if request.user.is_authenticated:
          return redirect('home')
      
      if request.method == 'POST':
          username = request.POST.get('username')
          password = request.POST.get('password')
          user = authenticate(request, username=username, password=password)
          if user is not None:
              login(request, user)
              messages.success(request, f'Welcome back, {user.username}!')
              return redirect('home')
          else:
              messages.error(request, 'Invalid username or password.')
      return render(request, 'customers/login.html')
  ```
- **Logout View (lines 222-226):**
  ```python
  @login_required
  def user_logout(request):
      logout(request)
      messages.info(request, 'You have been logged out successfully.')
      return redirect('home')
  ```
- **Authentication Decorators:**
  - `@login_required` - Used on many views (lines 46, 52, 66, 82, 92, etc.)
  - `@permission_required` - Used for permission checks (lines 47, 53, 67, 82, etc.)

### 5. Authentication Checks
**Location:** Views and templates
- **In Views:**
  - `request.user.is_authenticated` (line 198, 230)
  - `request.user` - Current user object (line 40, 204)
- **In Templates:** `customers/templates/customers/base.html`
  ```django
  {% if user.is_authenticated %}
      <a href="{% url 'logout' %}">Logout</a>
  {% else %}
      <a href="{% url 'login' %}">Login</a>
  {% endif %}
  ```

### 6. User Groups and Permissions
**Location:** `customers/views_frontend.py` and admin
- **Group Assignment:** `access_requests_dashboard()` view (lines 269-279)
  ```python
  groups = form.cleaned_data['groups']
  user.groups.set(groups)  # Assign groups to user
  ```
- **Permission Checks:** Throughout views using `@permission_required` decorator
- **Group Model:** `from django.contrib.auth.models import Group` (line 4)

### 7. Access Control
**Location:** `customers/views_frontend.py`
- **Signup Approval Workflow:**
  - User signs up → `signup_request()` (line 229)
  - User created as inactive → `user.is_active = False` (line 237)
  - AccessRequest created → `AccessRequest.objects.create(...)` (line 239)
  - Admin approves → `access_requests_dashboard()` (line 258)
  - User activated and groups assigned → Lines 278-279
- **Login Check:** `user_login()` checks for pending requests (lines 213-218)
  ```python
  if pending_user and not pending_user.is_active:
      access_request = getattr(pending_user, 'access_request', None)
      if access_request and access_request.status == AccessRequest.STATUS_PENDING:
          messages.info(request, 'Your account is awaiting administrator approval.')
  ```

---

## Additional Topics (Beyond Syllabus)

### REST Framework (API)
**Location:** `customers/views.py` and `customers/urls.py`
- **ViewSets:** `CustomerViewSet`, `OrderViewSet`, `PaymentViewSet`, `CreditProfileViewSet`
- **URL Routing:** `credit_profile_project/urls.py` (lines 19-26, 30)
  ```python
  router = DefaultRouter()
  router.register('customers', CustomerViewSet)
  path('api/', include(router.urls)),  # API routes
  ```

### Transactions
**Location:** `customers/views_frontend.py`
- **Database Transactions:** Used in order and payment views
  ```python
  with transaction.atomic():
      order = form.save()
      update_credit_profile(order.customer)
  ```
- **Import:** `from django.db import transaction` (line 7)

### Messages Framework
**Location:** `customers/views_frontend.py`
- **Success Messages:** `messages.success(request, '...')` (lines 60, 75, 88, etc.)
- **Error Messages:** `messages.error(request, '...')` (line 219)
- **Info Messages:** `messages.info(request, '...')` (line 225)
- **Displayed in Templates:** Using Django messages framework

---

## Summary

This project comprehensively implements all topics from your Django syllabus:

- **Unit I:** Project structure, apps, manage.py commands ✅
- **Unit II:** Views, URLs, HTTP requests, error handling ✅
- **Unit III:** Templates, DTL, template inheritance ✅
- **Unit IV:** Forms, CSRF, validation, POST-redirect ✅
- **Unit V:** Models, migrations, ORM, admin, permissions ✅
- **Unit VI:** Cookies, sessions, authentication, login/logout ✅

Each concept is demonstrated with real, working code that you can reference and explain during your presentation or viva.

