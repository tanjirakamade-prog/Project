from django.db import models

class Tour(models.Model):
    # Допустимые типы туров
    TOUR_TYPES = [
        ('beach', 'Пляжный'),
        ('excursion', 'Экскурсионный'),
        ('active', 'Активный отдых'),
        ('cruise', 'Круиз'),
    ]

    # Допустимые статусы
    STATUS_CHOICES = [
        ('active', 'Активен'),
        ('hot', 'Горящий тур'),
        ('archive', 'В архиве'),
    ]

    title = models.CharField(max_length=200, verbose_name="Название тура")
    country = models.CharField(max_length=100, verbose_name="Страна")
    resort = models.CharField(max_length=100, verbose_name="Курорт", blank=True)
    tour_type = models.CharField(max_length=20, choices=TOUR_TYPES, default='beach', verbose_name="Тип тура")
    price_from = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена от ($)")
    start_date = models.DateField(verbose_name="Дата вылета")
    duration = models.PositiveIntegerField(default=7, verbose_name="Длительность (ночей)")
    
    # Новые поля для детальной страницы
    description = models.TextField(verbose_name="Подробное описание", blank=True)
    program = models.TextField(verbose_name="Программа тура", help_text="Разделяйте дни новой строкой", blank=True)
    included = models.TextField(verbose_name="Что включено", help_text="Каждый пункт с новой строки", blank=True)
    not_included = models.TextField(verbose_name="Что НЕ включено", help_text="Каждый пункт с новой строки", blank=True)
    available_dates = models.CharField(max_length=255, verbose_name="Доступные даты", blank=True)
    
    is_active = models.BooleanField(default=True, verbose_name="Активен для показа")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class TourImage(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='tours/')
    alt_text = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return f"Фото для {self.tour.title}"
    

class Review(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя автора")
    tour_name = models.CharField(max_length=150, blank=True, verbose_name="В какой тур ездил")
    text = models.TextField(verbose_name="Текст отзыва")
    rating = models.PositiveIntegerField(default=5, verbose_name="Оценка (1-5)")
    is_approved = models.BooleanField(default=False, verbose_name="Одобрен для публикации")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Отзыв от {self.name} ({self.rating}★)"