from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.tours.urls')),
]

# ЭТОТ БЛОК ОБЯЗАТЕЛЕН ДЛЯ ОТОБРАЖЕНИЯ КАРТИНОК:
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)