from django.shortcuts import render, get_object_or_404
from .models import Tour
from .models import Review

def about_view(request):
    # Разделы: История, Лицензии, Команда
    return render(request, 'about.html')

def contacts_view(request):
    # Адрес, График, Карты
    return render(request, 'contacts.html')

def reviews_view(request):
    if request.method == 'POST':
        Review.objects.create(
            name=request.POST.get('name'),
            tour_name=request.POST.get('tour_name', ''),
            text=request.POST.get('text'),
            rating=request.POST.get('rating', 5)
        )
        messages.info(request, "Спасибо за отзыв! Он появится на сайте после модерации.")
        return redirect('reviews')
        
    reviews = Review.objects.filter(is_approved=True).order_by('-created_at')
    return render(request, 'reviews.html', {'reviews': reviews})

# 1. Главная страница
def index(request):
    hot_tours = Tour.objects.filter(status='hot', is_active=True)[:3]
    context = {
        'hot_tours': hot_tours,
    }
    return render(request, 'index.html', context)


# 2. Быстрый поиск туров
def search_tours_view(request):
    tours = Tour.objects.filter(is_active=True).exclude(status='archive')

    country_query = request.GET.get('country')
    date_query = request.GET.get('date')
    max_price_query = request.GET.get('max_price')

    if country_query:
        tours = tours.filter(country__iexact=country_query)

    if date_query:
        tours = tours.filter(start_date__gte=date_query)

    if max_price_query:
        tours = tours.filter(price_from__lte=max_price_query)

    context = {
        'tours': tours,
        'country_query': country_query,
        'date_query': date_query,
        'max_price_query': max_price_query,
    }
    return render(request, 'search_results.html', context)


# 3. Полный каталог туров
def catalog_view(request):
    tours = Tour.objects.filter(is_active=True).exclude(status='archive')

    # Фильтрация
    country_query = request.GET.get('country')
    date_query = request.GET.get('date')
    max_price_query = request.GET.get('max_price')
    tour_type_query = request.GET.get('tour_type')
    duration_query = request.GET.get('duration')

    if country_query:
        tours = tours.filter(country__iexact=country_query)

    if date_query:
        tours = tours.filter(start_date__gte=date_query)

    if max_price_query:
        tours = tours.filter(price_from__lte=max_price_query)

    if tour_type_query:
        tours = tours.filter(tour_type=tour_type_query)

    if duration_query:
        tours = tours.filter(duration=duration_query)

    # Сортировка
    sort_query = request.GET.get('sort', 'newest')

    if sort_query == 'price_asc':
        tours = tours.order_by('price_from')
    elif sort_query == 'price_desc':
        tours = tours.order_by('-price_from')
    elif sort_query == 'newest':
        tours = tours.order_by('-created_at')
    elif sort_query == 'popular':
        tours = tours.order_by('-status', '-created_at')

    context = {
        'tours': tours,
        'tour_types': Tour.TOUR_TYPES,
        'country_query': country_query,
        'date_query': date_query,
        'max_price_query': max_price_query,
        'tour_type_query': tour_type_query,
        'duration_query': duration_query,
        'sort_query': sort_query,
    }
    return render(request, 'catalog.html', context)


# 4. Детальная страница тура
def tour_detail_view(request, pk):
    tour = get_object_or_404(Tour, pk=pk, is_active=True)
    
    def text_to_list(text):
        if not text:
            return []
        return [line.strip() for line in text.split('\n') if line.strip()]

    context = {
        'tour': tour,
        'program_steps': text_to_list(tour.program),
        'included_list': text_to_list(tour.included),
        'not_included_list': text_to_list(tour.not_included),
        'available_dates_list': [d.strip() for d in tour.available_dates.split(',')] if tour.available_dates else []
    }
    return render(request, 'tour_detail.html', context)