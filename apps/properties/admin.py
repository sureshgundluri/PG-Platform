from django.contrib import admin
from .models import *
# Register your models here.
class PGPropertyAdmin(admin.ModelAdmin):
    list_display = ('name','city','pg_type','rent_cycle','is_active')
    search_fields = ('name','city')

class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'pg', 'capacity', 'is_active')
    search_fields = ('room_number',)
    list_filter = ('pg',)

class BedAdmin(admin.ModelAdmin):
    list_display = ('bed_code','room','status')
    search_fields = ('status','room')


admin.site.register(PGProperty,PGPropertyAdmin)
admin.site.register(Room,RoomAdmin)
admin.site.register(Bed,BedAdmin)