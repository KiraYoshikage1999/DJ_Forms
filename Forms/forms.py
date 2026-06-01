from django import forms
from django.forms import widgets
from django.core.exceptions import ValidationError



class UserForm(forms.Form):
    name = forms.CharField(initial="Alex", label="name",widget=forms.TextInput(
        attrs={
            "placeholder": "Enter your name",
            "class": "validate"
        }
    ))
    surname = forms.CharField(initial="Marahovskiy")
    age = forms.IntegerField(initial=18,min_value=18,max_value=99)
    num1 = forms.IntegerField(initial=0, min_value=0, max_value= 99)
    num2 = forms.IntegerField(initial=100 ,min_value=1, max_value=100) 
    gender = forms.CharField(max_length=40)
    email = forms.EmailField()


    def clean(self):
        cleaned_data = super().clean()
        
        num1 = cleaned_data.get('num1')
        num2 = cleaned_data.get('num2')

       
        if num1 is not None and num2 is not None:
            if num1 > num2:
                
                raise ValidationError(
                    "First number can't be bigger than second!"
                )
        
        return cleaned_data
            
