from django import forms
from .models import User

from django.core.exceptions import ValidationError

class SignupForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Password',
            'id': 'password'
        }),
        label='Password'
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirm Password',
            'id': 'confirm_password'
        }),
        label='Confirm Password'
    )
    role = forms.ChoiceField(
        choices=User.ROLE_CHOICES,
        widget=forms.RadioSelect,
        initial='seeker',
        label='Register As'
    )
    company_name = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Company Name',
            'id': 'company_name'
        }),
        label='Company Name'
    )

    class Meta:
            model = User
            fields = ['username', 'email', 'password', 'confirm_password', 'role', 'company_name', 'cv']
            
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        role = cleaned_data.get('role')
        cv = cleaned_data.get('cv')
        company_name = cleaned_data.get('company_name')

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', 'Passwords do not match.')

        if role == 'jobseeker':
            if not cv:
                self.add_error('cv', 'Please upload your CV.')
            else:
                allowed_extensions = ['.pdf', '.doc', '.docx']
                import os
                ext = os.path.splitext(cv.name)[1].lower()
                if ext not in allowed_extensions:
                    self.add_error('cv', 'Only PDF, DOC, and DOCX files are allowed.')
                if cv.size > 5 * 1024 * 1024:
                    self.add_error('cv', 'CV file size must be less than 5MB.')

        if role == 'employer' and not company_name:
            self.add_error('company_name', 'Company name is required.')

        return cleaned_data

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError('This email is already registered.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        user.role = self.cleaned_data['role']
        user.cv = self.cleaned_data.get('cv')
        user.company_name = self.cleaned_data.get('company_name')
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'placeholder': 'Username or Email',
        }),
        label='Username or Email'
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Password',
            'id': 'password',
        }),
        label='Password'
    )



class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'Email',
            'class': 'form-control',
        }),
        label='Email'
    )

class ResetPasswordForm(forms.Form):
    password1 = forms.CharField(
        label='New Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'New Password'})
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'})
    )

    def clean_password1(self):
        password1 = self.cleaned_data.get('password1')
        if not password1:
            raise forms.ValidationError("Password is required.")
        if len(password1) < 8:
            raise forms.ValidationError("Password must be at least 8 characters.")
        return password1

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don't match")
        return password2