from django.forms import ModelForm, Textarea
from  . import models

class TableForm(ModelForm):
    class Meta():
        model=models.Table
        fields=['text']
        widgets={
            'text': Textarea(attrs={'class': 'form_control', 'placeholder': 'Введите текст заявки'})
        }