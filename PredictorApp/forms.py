from django import forms

CITIES = [
    ('', '-- Select City --'),
    ('Kathmandu', 'Kathmandu'),
    ('Lalitpur', 'Lalitpur'),
    ('Bhaktapur', 'Bhaktapur'),
    ('Pokhara', 'Pokhara'),
    ('Chitwan', 'Chitwan'),
    ('Butwal', 'Butwal'),
    ('Biratnagar', 'Biratnagar'),
    ('Birgunj', 'Birgunj'),
    ('Dharan', 'Dharan'),
    ('Hetauda', 'Hetauda'),
]

FACES = [
    ('', '-- Select --'),
    ('East', 'East'),
    ('West', 'West'),
    ('North', 'North'),
    ('South', 'South'),
    ('North-East', 'North-East'),
    ('North-West', 'North-West'),
    ('South-East', 'South-East'),
    ('South-West', 'South-West'),
]

class PredictForm(forms.Form):
    city      = forms.ChoiceField(choices=CITIES)
    address   = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder': 'e.g. Baneshwor'}))
    bedrooms  = forms.IntegerField(min_value=1, max_value=20, widget=forms.NumberInput(attrs={'placeholder': '3'}))
    bathrooms = forms.IntegerField(min_value=1, max_value=20, widget=forms.NumberInput(attrs={'placeholder': '2'}))
    floors    = forms.FloatField(min_value=0, widget=forms.NumberInput(attrs={'placeholder': '2', 'step': '0.5'}))
    parking   = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'placeholder': '1'}))
    face      = forms.ChoiceField(choices=FACES)
    area      = forms.FloatField(min_value=0.1, widget=forms.NumberInput(attrs={'placeholder': '4.5', 'step': '0.1'}))