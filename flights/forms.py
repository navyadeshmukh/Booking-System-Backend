from django import forms
from .models import Flight

class FlightSearchForm(forms.Form):
    origin = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'From'}))
    destination = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'To'}))
    departure_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    passengers = forms.IntegerField(required=False, min_value=1, max_value=9)
