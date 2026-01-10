from django.contrib import admin
from .models import *
# Register your models here.
class TenantAdmin(admin.ModelAdmin):
    list_display = (
        'name','mobile_number','bed','stay_type','status'
    )
    search_fields = ('name','mobile_number')
    list_filter = ('stay_type','status')


admin.site.register(Tenant,TenantAdmin)

