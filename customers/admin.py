from django.contrib import admin
from django.utils.html import format_html
from .models import Customer, Order, Payment, CreditProfile, AccessRequest

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('customer_id', 'name', 'email', 'phone', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('customer_id', 'name', 'email', 'phone')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    list_per_page = 25

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'customer', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('order_id', 'customer__name', 'customer__customer_id')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    list_per_page = 25
    raw_id_fields = ('customer',)

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('payment_id', 'order', 'amount', 'method', 'success_badge', 'created_at')
    list_filter = ('success', 'method', 'created_at')
    search_fields = ('payment_id', 'order__order_id', 'order__customer__name')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    list_per_page = 25
    raw_id_fields = ('order',)
    
    def success_badge(self, obj):
        if obj.success:
            return format_html('<span style="color: green; font-weight: bold;">✓ Success</span>')
        return format_html('<span style="color: red; font-weight: bold;">✗ Failed</span>')
    success_badge.short_description = 'Status'

@admin.register(CreditProfile)
class CreditProfileAdmin(admin.ModelAdmin):
    list_display = ('customer', 'credit_score', 'risk_level_badge', 'total_spent', 'total_paid', 'outstanding_balance', 'total_orders', 'last_updated')
    list_filter = ('risk_level', 'last_updated')
    search_fields = ('customer__name', 'customer__customer_id')
    readonly_fields = ('total_spent', 'total_orders', 'avg_order_value', 'total_paid', 'outstanding_balance', 'credit_score', 'risk_level', 'last_updated')
    ordering = ('-credit_score',)
    list_per_page = 25
    raw_id_fields = ('customer',)
    
    def risk_level_badge(self, obj):
        colors = {'Low': 'green', 'Medium': 'orange', 'High': 'red', 'Unknown': 'gray'}
        color = colors.get(obj.risk_level, 'gray')
        return format_html('<span style="color: {}; font-weight: bold;">{}</span>', color, obj.risk_level)
    risk_level_badge.short_description = 'Risk Level'
    
    def has_add_permission(self, request):
        return False  # Credit profiles are auto-generated
    
    def has_delete_permission(self, request, obj=None):
        return False  # Prevent manual deletion


@admin.register(AccessRequest)
class AccessRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'status', 'requested_at', 'decided_by', 'decided_at')
    list_filter = ('status', 'requested_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('user', 'requested_at', 'decided_at', 'decided_by')