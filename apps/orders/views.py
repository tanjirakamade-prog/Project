from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Order
from apps.tours.models import Tour

def create_order_view(request):
    if request.method == 'POST':
        tour_id = request.POST.get('tour_id')
        tour = Tour.objects.get(id=tour_id) if tour_id else None
        
        order = Order.objects.create(
            tour=tour,
            name=request.POST.get('name'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email'),
            tourists_count=request.POST.get('tourists_count', 1),
            preferred_date=request.POST.get('preferred_date'),
            comment=request.POST.get('comment', '')
        )
        
        # 1. Уведомление менеджеру
        admin_message = f"Новая заявка №{order.id}!\nКлиент: {order.name}\nТелефон: {order.phone}\nEmail: {order.email}\nТур: {order.tour if order.tour else 'Консультация'}"
        send_mail(
            'Новая заявка на сайт Manas Travel',
            admin_message,
            settings.DEFAULT_FROM_EMAIL,
            ['manager@manastravel.com'], # Почта менеджера
            fail_silently=True,
        )
        
        # 2. Подтверждение клиенту
        client_message = f"Здравствуйте, {order.name}!\nМы получили вашу заявку на тур. Наш менеджер свяжется с вами в ближайшее время по телефону {order.phone}."
        send_mail(
            'Ваша заявка принята — Manas Travel',
            client_message,
            settings.DEFAULT_FROM_EMAIL,
            [order.email],
            fail_silently=True,
        )

        messages.success(request, "Заявка успешно отправлена! Менеджер свяжется с вами.")
        return redirect('home')
        
    return redirect('catalog')