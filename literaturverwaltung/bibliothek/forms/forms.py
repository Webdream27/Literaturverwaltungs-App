from django import forms
from ..models import Buch

class BuchForm(forms.ModelForm):
    class Meta:
        model  = Buch
        fields = ["autor", "titel", "erscheinungsjahr", "verlag", "isbn"]
        widgets = {
            "erscheinungsjahr": forms.NumberInput(attrs={"min":1000,"max":9999})
        }


