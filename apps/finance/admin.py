from django.contrib import admin
from .models import *
# Register your models here.

class RentLedgerAdmin(admin.ModelAdmin):
    list_display = (
        'tenant',
        'period_start',
        'period_end',
        'rent_amount',
        'is_settled'
    )
    list_filter = ('is_settled',)
    search_fields = ('tenant__name',)

class PaymentAdmin(admin.ModelAdmin):
    list_display =(
        'tenant',
        'amount_paid',
        'payment_mode',
        'payment_date',
    )
    list_filter = ('payment_mode',)
    search_fields = ('tenant_name',)

admin.site.register(RentLedger,RentLedgerAdmin)
admin.site.register(Payment,PaymentAdmin)