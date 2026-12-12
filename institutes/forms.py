from django import forms
from .models import Location


class LocationAdminForm(forms.ModelForm):

    class Meta:
        model = Location
        fields = "__all__"