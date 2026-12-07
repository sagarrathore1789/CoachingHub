
from django.shortcuts import render
from django.db.models import Q
from .models import Institute


def home(request):
    query = request.GET.get('q', '').strip()

    institutes = Institute.objects.filter(
        is_active=True
    ).select_related(
        'category'
    ).prefetch_related(
        'branches',
        'courses'
    )

    if query:
        institutes = institutes.filter(
            Q(name__icontains=query) |
            Q(branches__city__icontains=query) |
            Q(branches__state__icontains=query) |
            Q(branches__area__icontains=query) |
            Q(courses__name__icontains=query)
        ).distinct()

    context = {
        'institutes': institutes,
        'query': query,
    }

    return render(request, 'institutes/home.html', context)
