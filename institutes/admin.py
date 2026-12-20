
from django.contrib import admin
from .forms import LocationAdminForm
from .models import (
    Category,
    Course,
    Institute,
    InstituteCourse,
    Branch,
    Contact,
    Location,
)


# CATEGORY ADMIN
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)


# COURSE ADMIN
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)


# INSTITUTE COURSE INLINE
class InstituteCourseInline(admin.TabularInline):
    model = InstituteCourse
    extra = 1
    autocomplete_fields = ['course']


# INSTITUTE ADMIN
@admin.register(Institute)
class InstituteAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'category',
        'established_year',
        'is_active',
        'is_verified',
    )

    list_filter = (
        'category',
        'is_active',
        'is_verified',
    )

    search_fields = (
        'name',
        'founder',
    )

    inlines = [InstituteCourseInline]



# INSTITUTE COURSE ADMIN
@admin.register(InstituteCourse)
class InstituteCourseAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'institute',
        'course',
        'fees',
    )

    list_filter = (
        'course',
    )

    search_fields = (
        'institute__name',
        'course__name',
    )

    list_editable = (
        'fees',
    )

    autocomplete_fields = [
        'institute',
        'course',
    ]


# BRANCH ADMIN
@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'institute',
        'branch_name',
        'city',
        'state',
        'is_active',
        'is_verified',
    )

    list_filter = (
        'state',
        'city',
        'is_active',
        'is_verified',
    )

    search_fields = (
        'institute__name',
        'branch_name',
        'city',
        'area',
    )

    autocomplete_fields = ['institute']


# CONTACT ADMIN
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'branch',
        'contact_type',
        'value',
        'label',
        'is_primary',
        'is_verified',
    )

    list_filter = (
        'contact_type',
        'is_primary',
        'is_verified',
    )

    search_fields = (
        'value',
        'label',
        'branch__institute__name',
        'branch__city',
    )

    list_editable = (
        'is_primary',
        'is_verified',
    )

    autocomplete_fields = ['branch']


# LOCATION ADMIN

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):

    form = LocationAdminForm
    change_form_template = "admin/institutes/location/change_form.html"

    list_display = (
        'id',
        'branch',
        'latitude',
        'longitude',
        'is_verified',
    )

    autocomplete_fields = ['branch']

    readonly_fields = ('get_coordinates_help',)

    fields = (
        'branch',
        'get_coordinates_help',
        'latitude',
        'longitude',
        'is_verified',
    )

    @admin.display(description="Automatic Coordinate Lookup")
    def get_coordinates_help(self, obj):
        from django.utils.html import format_html

        return format_html(
    '<button type="button" class="button" '
    'id="get-coordinates-btn">{}</button>'
    '<p id="coordinate-result" style="margin-top:10px;"></p>',
    "Get Coordinates"
)