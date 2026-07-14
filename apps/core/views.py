from django.shortcuts import render
from apps.tours.models import Tour
from apps.review.models import Review

def home_page(request):
    main_banners_tour = Tour.objects.filter(is_active=True, status='active').first()
    hot_tours = Tour.objects.filter(is_active=True, status='hot')[:3]
    approved_reviews = Review.objects.filter(is_approved=True)[:5]
    context = {
        'banners_tours': main_banners_tour,
        'hot_tours': hot_tours,
        'review': approved_reviews,
    }
    return render(request, 'core/home.html', context)