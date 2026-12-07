
from django.contrib import admin
from .models import Slot, Booking


@admin.register(Slot)
class SlotAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'type', 'date', 'seats')
    list_filter = ('type', 'date')
    search_fields = ('title',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slot', 'phone', 'qty', 'amount', 'status', 'created_at')
    list_filter = ('status', 'home')
    search_fields = ('name', 'phone')
