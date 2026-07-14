from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

RATING_CHOICES = [
    (1, '⭐'),
    (2, '⭐⭐'),
    (3, '⭐⭐⭐'),
    (4, '⭐⭐⭐⭐'),
    (5, '⭐⭐⭐⭐⭐')
]

class Review(models.Model):
    name = models.CharField('имя клиента', max_length=100)
    avatar = models.ImageField('фото', upload_to='reviews_avatar')
    text = models.TextField('Текст отзывы')
    rating = models.PositiveIntegerField(
        'Оценка',
        choices=RATING_CHOICES,
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    date_published = models.DateField('Отзыв', auto_now_add=True)
    is_approved = models.BooleanField('Одобрен для публикации', default=False)


    class Meta:
        verbose_name = 'отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-date_published']

    def __str__(self):
        return f"Отзывы от {self.name} - {self.get_rating_display()}"
    