from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'phone', 'amount', 'status', 'checkout_request_id', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('phone', 'checkout_request_id')
