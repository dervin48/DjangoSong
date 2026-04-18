from django import forms
from .models import Cancion


class CancionForm(forms.ModelForm):

    class Meta:
        model = Cancion
        fields = ['titulo', 'artista', 'popularidad']

    def clean_popularidad(self):
        popularidad = self.cleaned_data.get('popularidad')

        if popularidad < 1 or popularidad > 10:
            raise forms.ValidationError("La popularidad debe estar entre 1 y 10")

        return popularidad