
from django.urls import path
from . import views

urlpatterns = [
     path('', views.home, name='home'),
    path('institutes/', views.institute_list, name='institute_list'),
    path('institute/<int:pk>/', views.institute_detail, name='institute_detail'),

    path(
        'geocode-branch/<int:branch_id>/',
        views.geocode_branch,
        name='geocode_branch'
    ),
]
