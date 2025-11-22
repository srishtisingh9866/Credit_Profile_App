from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate, get_user_model
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import Group
from django.contrib import messages
from django.http import HttpResponseNotFound, HttpResponseServerError
from django.db import transaction
from django.utils import timezone

from .models import Customer, Order, Payment, CreditProfile, AccessRequest
from .forms import (
    CustomerForm,
    OrderForm,
    PaymentForm,
    SignupForm,
    AccessApprovalForm,
)
from .models import update_credit_profile

User = get_user_model()

def home(request):
    # Store visit count in session
    visit_count = request.session.get('visit_count', 0)
    request.session['visit_count'] = visit_count + 1
    
    # Store user preference in cookie (if not already set)
    theme = request.COOKIES.get('theme', 'light')
    
    stats = {
        'customers': Customer.objects.count(),
        'orders': Order.objects.count(),
        'payments': Payment.objects.count(),
        'profiles': CreditProfile.objects.count(),
    }

    context = {
        'visit_count': request.session.get('visit_count', 0),
        'theme': theme,
        'user': request.user,
        'stats': stats,
        'latest_update': CreditProfile.objects.order_by('-last_updated').first(),
    }
    return render(request, 'customers/home.html', context)

@login_required
@permission_required('customers.view_customer', raise_exception=True)
def customers_list(request):
    customers = Customer.objects.all().order_by('-created_at')
    return render(request, 'customers/customers.html', {'customers': customers})

@login_required
@permission_required('customers.add_customer', raise_exception=True)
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

@login_required
@permission_required('customers.change_customer', raise_exception=True)
def customer_edit(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            customer = form.save()
            update_credit_profile(customer)
            messages.success(request, f'Customer {customer.name} updated successfully!')
            return redirect('customers_list')
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'customers/customer_form.html', {'form': form, 'customer': customer, 'title': 'Edit Customer'})

@login_required
@permission_required('customers.delete_customer', raise_exception=True)
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer_name = customer.name
        customer.delete()
        messages.success(request, f'Customer {customer_name} deleted successfully!')
        return redirect('customers_list')
    return render(request, 'customers/customer_confirm_delete.html', {'customer': customer})

@login_required
@permission_required('customers.view_order', raise_exception=True)
def orders_list(request):
    orders = Order.objects.select_related('customer').all().order_by('-created_at')
    return render(request, 'customers/orders.html', {'orders': orders})

@login_required
@permission_required('customers.add_order', raise_exception=True)
def order_create(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = form.save()
                update_credit_profile(order.customer)
            messages.success(request, f'Order {order.order_id} created successfully!')
            return redirect('orders_list')
    else:
        form = OrderForm()
    return render(request, 'customers/order_form.html', {'form': form, 'title': 'Create Order'})

@login_required
@permission_required('customers.change_order', raise_exception=True)
def order_edit(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            with transaction.atomic():
                order = form.save()
                update_credit_profile(order.customer)
            messages.success(request, f'Order {order.order_id} updated successfully!')
            return redirect('orders_list')
    else:
        form = OrderForm(instance=order)
    return render(request, 'customers/order_form.html', {'form': form, 'order': order, 'title': 'Edit Order'})

@login_required
@permission_required('customers.delete_order', raise_exception=True)
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order_id = order.order_id
        customer = order.customer
        order.delete()
        update_credit_profile(customer)
        messages.success(request, f'Order {order_id} deleted successfully!')
        return redirect('orders_list')
    return render(request, 'customers/order_confirm_delete.html', {'order': order})

@login_required
@permission_required('customers.view_payment', raise_exception=True)
def payments_list(request):
    payments = Payment.objects.select_related('order', 'order__customer').all().order_by('-created_at')
    return render(request, 'customers/payments.html', {'payments': payments})

@login_required
@permission_required('customers.add_payment', raise_exception=True)
def payment_create(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                payment = form.save()
                update_credit_profile(payment.order.customer)
            messages.success(request, f'Payment {payment.payment_id} recorded successfully!')
            return redirect('payments_list')
    else:
        form = PaymentForm()
    return render(request, 'customers/payment_form.html', {'form': form, 'title': 'Create Payment'})

@login_required
@permission_required('customers.change_payment', raise_exception=True)
def payment_edit(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        form = PaymentForm(request.POST, instance=payment)
        if form.is_valid():
            with transaction.atomic():
                payment = form.save()
                update_credit_profile(payment.order.customer)
            messages.success(request, f'Payment {payment.payment_id} updated successfully!')
            return redirect('payments_list')
    else:
        form = PaymentForm(instance=payment)
    return render(request, 'customers/payment_form.html', {'form': form, 'payment': payment, 'title': 'Edit Payment'})

@login_required
@permission_required('customers.delete_payment', raise_exception=True)
def payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == 'POST':
        payment_id = payment.payment_id
        customer = payment.order.customer
        payment.delete()
        update_credit_profile(customer)
        messages.success(request, f'Payment {payment_id} deleted successfully!')
        return redirect('payments_list')
    return render(request, 'customers/payment_confirm_delete.html', {'payment': payment})

@login_required
def profiles_list(request):
    profiles = CreditProfile.objects.select_related('customer').all().order_by('-credit_score')
    return render(request, 'customers/profiles.html', {'profiles': profiles})

def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Store login time in session
            request.session['last_login'] = str(request.user.last_login) if hasattr(request.user, 'last_login') else 'First login'
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.POST.get('next') or request.GET.get('next') or 'home'
            return redirect(next_url)
        else:
            pending_user = User.objects.filter(username=username).first()
            if pending_user and not pending_user.is_active:
                access_request = getattr(pending_user, 'access_request', None)
                if access_request and access_request.status == AccessRequest.STATUS_PENDING:
                    messages.info(request, 'Your account is awaiting administrator approval. You will receive access once it is approved.')
                    return redirect('login')
            messages.error(request, 'Invalid username or password.')
    return render(request, 'customers/login.html')

@login_required
def user_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')


def signup_request(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.save()
            AccessRequest.objects.create(
                user=user,
                note=form.cleaned_data['reason'],
            )
            messages.success(request, 'Thanks for signing up! Your request is pending administrator approval.')
            return redirect('signup_pending')
    else:
        form = SignupForm()
    return render(request, 'customers/signup.html', {'form': form})


def signup_pending(request):
    status = request.GET.get('status', 'pending')
    template = 'customers/signup_pending.html' if status == 'pending' else 'customers/signup_rejected.html'
    return render(request, template)


@login_required
@permission_required('auth.change_user', raise_exception=True)
def access_requests_dashboard(request):
    pending_requests = AccessRequest.objects.select_related('user').filter(status=AccessRequest.STATUS_PENDING)

    if request.method == 'POST':
        request_id = request.POST.get('request_id')
        action = request.POST.get('action')
        access_request = get_object_or_404(AccessRequest, pk=request_id)

        if action == 'approve':
            form = AccessApprovalForm(request.POST)
            if form.is_valid():
                groups = form.cleaned_data['groups']
            else:
                groups = Group.objects.none()
            access_request.status = AccessRequest.STATUS_APPROVED
            access_request.decided_at = timezone.now()
            access_request.decided_by = request.user
            access_request.save()

            user = access_request.user
            user.is_active = True
            user.groups.set(groups)
            user.save()
            messages.success(request, f'Approved access for {user.username}.')
            return redirect('access_requests')
        elif action == 'reject':
            access_request.reject(request.user)
            messages.warning(request, f'Rejected access for {access_request.user.username}.')
            return redirect('access_requests')

    context = {
        'pending_requests': pending_requests,
        'group_choices': Group.objects.all(),
    }
    return render(request, 'customers/access_requests.html', context)

def handler404(request, exception):
    return render(request, 'customers/404.html', status=404)

def handler500(request):
    return render(request, 'customers/500.html', status=500)
