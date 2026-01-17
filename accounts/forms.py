from django import forms
from django.contrib.auth.models import User
from .models import Account


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    phone = forms.CharField(max_length=15)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])  # 🔥 IMPORTANT
        if commit:
            user.save()
        return user



class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
    )



class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = [
            'full_name',
            'email',
            'phone',
            'profile_pic',
            'address_line',
            'city',
            'state',
            'pincode'
        ]


class AddressForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = [
            'address_line',
            'city',
            'state',
            'pincode'
        ]