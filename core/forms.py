from django import forms
from .models import DemandeDevis


class DemandeDevisForm(forms.ModelForm):
    class Meta:
        model = DemandeDevis
        fields = ['nom', 'email', 'service', 'message']