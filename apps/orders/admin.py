from django.contrib import admin
from apps.orders.models import Order


class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone', 'tour', 'people_count', 'status', 'created_at')
    list_filter = ('status', 'tour', 'created_at')
    search_fields = ('full_name', 'phone', 'email')
    list_editable = ('status')