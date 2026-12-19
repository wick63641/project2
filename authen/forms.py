from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2'
        ]
        
        
class ResetPasswordForm(forms.Form):
    old_pasw = forms.CharField(widget=forms.PasswordInput())
    new_pasw = forms.CharField(widget=forms.PasswordInput())
    con_pasw = forms.CharField(widget=forms.PasswordInput())
    def clean(self):
        cleaned_data = super().clean()
        new_pasw = cleaned_data.get('new_pasw')
        con_pasw = cleaned_data.get('con_pasw')
        if new_pasw and con_pasw:
            if new_pasw != con_pasw:
                raise forms.ValidationError(
                    'New password and confirm password are not matching'
                )
        return cleaned_data
    

class ForgotPasswordForm(forms.Form):
    uname = forms.CharField(label='Username')

class NewPasswordForm(forms.Form):
    new_pasw = forms.CharField(widget=forms.PasswordInput())
    conf_pasw = forms.CharField( widget=forms.PasswordInput())
    def clean(self):
        data = super().clean()
        new = data.get('new_pasw')
        confirm = data.get('conf_pasw')
        if new and confirm:
            if new != confirm:
                raise forms.ValidationError(
                    'New password and confirm password are not matching'
                )
        return data