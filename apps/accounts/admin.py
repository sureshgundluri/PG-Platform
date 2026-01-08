from django.contrib import admin
from .models import *
# Register your models here.
class UserAdmin(admin.ModelAdmin):
    list_display=('name','mobile_number','role','is_active')
    search_fields =('name','mobile_number')

admin.site.register(User,UserAdmin)
