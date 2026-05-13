from django import forms
from languages.models import ProgLanguages

class ProgLangForm(forms.ModelForm):
    class Meta:
        model = ProgLanguages
        fields = "__all__"

        #если вдруг только определенные
        #fields = "title description".split()

        