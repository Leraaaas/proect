from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email', 'full_name', 'telegram_chat_id')

class UserLoginForm(forms.Form):
    email = forms.EmailField(label='Email')
    password = forms.CharField(widget=forms.PasswordInput, label='пароль')

class PasswordResetRequestForm(forms.Form):
    email =forms.EmailField(label='Email')

class SetNewPasswordForm(forms.Form):
    new_password1= forms.CharField(widget=forms.PasswordInput, label="новый пароль")
    new_password2= forms.CharField(widget=forms.PasswordInput, label="повторите пароль")
