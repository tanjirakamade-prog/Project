from django.contrib import admin
from .models import Tour, TourImage

# Позволяет добавлять фотографии прямо на странице редактирования тура
class TourImageInline(admin.TabularInline):
    model = TourImage
    extra = 1

@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ('title', 'country', 'resort', 'tour_type', 'price_from', 'start_date', 'is_active', 'status')
    list_filter = ('country', 'tour_type', 'is_active', 'status')
    search_fields = ('title', 'country', 'resort')
    inlines = [TourImageInline]

@admin.register(TourImage)
class TourImageAdmin(admin.ModelAdmin):
    list_display = ('tour', 'image')