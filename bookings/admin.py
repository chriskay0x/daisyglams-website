from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    # This configures the columns she sees in the dashboard
    list_display = ('customer_name', 'appointment_date', 'appointment_time', 'is_confirmed')
    list_filter = ('is_confirmed', 'appointment_date')
    search_fields = ('customer_name', 'customer_phone')