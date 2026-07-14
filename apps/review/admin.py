from django.contrib import admin
from apps.review.models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'date_published', 'is_approved')
    list_filter = ('rating', 'is_approved', 'date_published')
    search_fields = ('name', 'text')
    list_editable = ('is_approved',)