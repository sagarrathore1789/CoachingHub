from .models import Institute, Category, Course, Branch, Location,get_object_or_404
from django.db.models import Q
from django.shortcuts import render
from django.urls import reverse

from .models import Institute, Category, Course, Branch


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

    return render(request, 'institutes/home.html', {
        'institutes': institutes,
        'query': query,
    })



def institute_list(request):
    query = request.GET.get('q', '').strip()
    city = request.GET.get('city', '').strip()
    state = request.GET.get('state', '').strip()
    category_id = request.GET.get('category', '').strip()
    course_id = request.GET.get('course', '').strip()

    # Get all institutes, including inactive ones.
    institutes = Institute.objects.all().select_related(
        'category'
    ).prefetch_related(
        'branches',
        'branches__location',
        'courses'
    )

    # Search institute name and related information.
    if query:
        institutes = institutes.filter(
            Q(name__icontains=query) |
            Q(branches__city__icontains=query) |
            Q(branches__state__icontains=query) |
            Q(branches__area__icontains=query) |
            Q(courses__name__icontains=query)
        )

    # City filter
    if city:
        institutes = institutes.filter(
            branches__city__iexact=city,
            branches__is_active=True
        )

    # State filter
    if state:
        institutes = institutes.filter(
            branches__state__iexact=state,
            branches__is_active=True
        )

    # Category filter
    if category_id.isdigit():
        institutes = institutes.filter(
            category_id=int(category_id)
        )

    # Course filter
    if course_id.isdigit():
        institutes = institutes.filter(
            courses__id=int(course_id)
        )

    institutes = institutes.distinct().order_by('name')

    # Categories and courses
    categories = Category.objects.all().order_by('name')
    courses = Course.objects.all().order_by('name')

    # City dropdown
    cities = Branch.objects.filter(
        is_active=True
    ).values_list(
        'city', flat=True
    ).distinct().order_by('city')

    # State dropdown
    states = Branch.objects.filter(
        is_active=True
    ).values_list(
        'state', flat=True
    ).distinct().order_by('state')

    # Prepare map markers
    map_points = []

    for institute in institutes:
        for branch in institute.branches.all():

            if not branch.is_active:
                continue

            try:
                location = branch.location
            except Location.DoesNotExist:
                continue

            if not location.is_verified:
                continue

            if location.latitude is None or location.longitude is None:
                continue

            map_points.append({
                'name': institute.name,
                'branch': branch.branch_name or branch.city,
                'city': branch.city,
                'address': branch.address,
                'latitude': float(location.latitude),
                'longitude': float(location.longitude),
                'detail_url': reverse(
                    'institute_detail',
                    args=[institute.pk]
                ),
            })

    context = {
        'institutes': institutes,
        'categories': categories,
        'courses': courses,
        'cities': cities,
        'states': states,
        'query': query,
        'selected_city': city,
        'selected_state': state,
        'selected_category': category_id,
        'selected_course': course_id,
        'map_points': map_points,
    }

    return render(
        request,
        'institutes/institute_list.html',
        context
    )


def institute_detail(request, pk):
    institute = get_object_or_404(
        Institute.objects.filter(is_active=True)
        .select_related('category')
        .prefetch_related(
            'branches__contacts',
            'courses'
        ),
        pk=pk
    )

    branches = institute.branches.filter(is_active=True)
    courses = institute.courses.all()

    return render(
        request,
        'institutes/institute_detail.html',
        {
            'institute': institute,
            'branches': branches,
            'courses': courses,
        }
    )
