from django import forms
from .models import Hotel

class HotelSearchForm(forms.Form):
    city = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'City'}))
    check_in = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    check_out = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    rating = forms.IntegerField(required=False, min_value=1, max_value=5)
