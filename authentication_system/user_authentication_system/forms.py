
from django import forms
from .models import User


class Singupform(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)


    class Meta :
        model = User
        fields = ['username','gmail','password','bio']
    