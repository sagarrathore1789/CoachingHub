
from django.contrib import admin
from .models import (
    Category,
    Course,
    Institute,
    InstituteCourse,
    Branch,
    Contact,
    Location,
)

admin.site.register(Category)
admin.site.register(Course)
admin.site.register(Institute)
admin.site.register(InstituteCourse)
admin.site.register(Branch)
admin.site.register(Contact)
admin.site.register(Location)
