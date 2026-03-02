from django.forms import ModelForm
from .models import Net

class Blockform(ModelForm):
    class Meta:
        model = Net
        fields = [
            'title',
            'content',
            'author'
        ]





