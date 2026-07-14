from django.db import models
from apps.tours.models import Tour

ORDER_STATUSES = [
    ('new', 'Новая'),
    ('processing', 'В оброботке'),
    ('confirmed', 'Подтверждена'),
    ('closed', 'Отменена'), 
]
class Order(models.Model):
    full_name = models.CharField('ФИО клиент',max_length=255)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email', blank=True)

tour = models.ForeignKey(
    Tour,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='orders',
    verbose_name='Выбранный тур'
)
people_count = models.PositiveIntegerField('Количество людей', default=1)
start_date = models.DateField('До начала (жедаемая)')
comment = models.TextField('Комментарий', blank=True)
status = models.CharField('Статус заявки', max_length=20, choices=ORDER_STATUSES, default='new')

created_at = models.DateField('Дата создание',auto_now_add=True)
updated_at = models.DateField('Дата обновление', auto_now=True)

class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['created_at']

def __str__(self):
    return f"{self.id} - {self.full_name} ({self.get_status_display()})"



from django.db import models
from apps.tours.models import Tour

class Order(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Выбранный тур")
    name = models.CharField(max_length=100, verbose_name="Имя")
    phone = models.CharField(max_length=30, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")
    tourists_count = models.PositiveIntegerField(default=1, verbose_name="Количество туристов")
    preferred_date = models.DateField(verbose_name="Предпочтительная дата",blank=True, null=True)
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата подачи")
    is_processed = models.BooleanField(default=False, verbose_name="Обработано менеджером")

    def __str__(self):
        return f"Заявка №{self.id} от {self.name}"