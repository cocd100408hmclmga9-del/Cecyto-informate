from django import forms
from .models import Reporte

class ReporteForm(forms.ModelForm):
    class Meta:
        model = Reporte
        # Lista los campos exactos de tu modelo que el usuario va a llenar
        fields = ['titulo', 'categoria', 'descripcion', 'evidencia']
        
        # Opcional: Agrega clases CSS (ej. Bootstrap) o placeholders
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Falla eléctrica'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'evidencia': forms.FileInput(attrs={'class': 'form-control'}),
        }