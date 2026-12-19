
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.urls import reverse
import requests
from django.http import JsonResponse

from .models import (
    Institute,
    Category,
    Course,
    Branch,
    Location,
)

def home(request):

    institutes = (
        Institute.objects
        .filter(is_active=True)
        .select_related('category')
        .prefetch_related('branches__location')
    )

    branch_locations = []

    for institute in institutes:

        for branch in institute.branches.all():

            if not branch.is_active:
                continue

            location = getattr(branch, 'location', None)

            if location and location.latitude is not None and location.longitude is not None:

                branch_locations.append({
                    'institute': institute.name,
                    'branch': branch.branch_name or branch.city,
                    'city': branch.city,
                    'latitude': float(location.latitude),
                    'longitude': float(location.longitude),
                    'url': reverse(
                        'institute_detail',
                        args=[institute.pk]
                    )
                })

    return render(
        request,
        'institutes/home.html',
        {
            'institutes': institutes,
            'branch_locations': branch_locations,
        }
    )
def institute_list(request):

    query = request.GET.get('q', '').strip()
    city = request.GET.get('city', '').strip()
    state = request.GET.get('state', '').strip()
    category_id = request.GET.get('category', '').strip()
    course_id = request.GET.get('course', '').strip()

    # Get institutes
    institutes = Institute.objects.all().select_related(
        'category'
    ).prefetch_related(
        'branches',
        'branches__location',
        'courses'
    )

    # Search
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

    # Filter dropdown data
    categories = Category.objects.all().order_by('name')
    courses = Course.objects.all().order_by('name')

    cities = Branch.objects.filter(
        is_active=True
    ).values_list(
        'city', flat=True
    ).distinct().order_by('city')

    states = Branch.objects.filter(
        is_active=True
    ).values_list(
        'state', flat=True
    ).distinct().order_by('state')

    # OpenStreetMap marker data
    map_points = []

    for institute in institutes:
        for branch in institute.branches.all():

            if not branch.is_active:
                continue

            try:
                location = branch.location
            except Location.DoesNotExist:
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
        Institute.objects.select_related(
            'category'
        ).prefetch_related(
            'courses',
            'branches',
            'branches__contacts',
            'branches__location'
        ),
        pk=pk
    )

    branches = institute.branches.filter(
        is_active=True
    )

    # Prepare map markers for this institute's branches
    map_points = []

    for branch in branches:

        try:
            location = branch.location
        except Location.DoesNotExist:
            continue

        if location.latitude is None or location.longitude is None:
            continue

        map_points.append({
            'name': institute.name,
            'branch': branch.branch_name or branch.city,
            'city': branch.city,
            'state': branch.state,
            'address': branch.address,
            'latitude': float(location.latitude),
            'longitude': float(location.longitude),
        })

    context = {
        'institute': institute,
        'branches': branches,
        'map_points': map_points,
    }

    return render(
        request,
        'institutes/institute_detail.html',
        context
    )
def geocode_branch(request, branch_id):
    if request.method != "GET":
        return JsonResponse(
            {"error": "Only GET requests are allowed."},
            status=405
        )

    branch = get_object_or_404(Branch, pk=branch_id)

    address = ", ".join(filter(None, [
        branch.area,
        branch.city,
        branch.state,
        "India",
    ]))

    try:
        response = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={
                "q": address,
                "format": "jsonv2",
                "limit": 1,
            },
            headers={
                "User-Agent": "CoachingHub/1.0 (local Django directory project)"
            },
            timeout=15,
        )

        response.raise_for_status()
        results = response.json()

        if not results:
            return JsonResponse({
                "error": "No matching location found. Check the branch address."
            }, status=404)

        return JsonResponse({
            "latitude": results[0]["lat"],
            "longitude": results[0]["lon"],
            "display_name": results[0]["display_name"],
        })

    except requests.RequestException:
        return JsonResponse({
            "error": "Location service is temporarily unavailable."
        }, status=503)