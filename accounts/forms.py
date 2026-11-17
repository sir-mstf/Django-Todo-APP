from . import models
from django import forms
from django.core import validators
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import (
    MinimumLengthValidator,
    CommonPasswordValidator,
    NumericPasswordValidator,
    )


class SignupForm(forms.Form):
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(),
        validators=[
            validators.EmailValidator(),
            validators.MaxLengthValidator(100)
        ],
    )

    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput,
        validators=[validators.MaxLengthValidator(100)
                    , MinimumLengthValidator(min_length=8)
                    , CommonPasswordValidator()
                    , NumericPasswordValidator()],
    )

    confirm_password = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput,
        validators=[validators.MaxLengthValidator(100)],
    )

    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise ValidationError('passwords do not match')
        return password
        # if password and confirm_password:
        #     if password != confirm_password:
        #         raise ValidationError('passwords do not match')
        #     return password
        # raise ValidationError('Password can not be empty')


class LoginForm(forms.Form):
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(),
        validators=[
            validators.EmailValidator(),
            validators.MaxLengthValidator(100)
        ]
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput,
        validators=[validators.MaxLengthValidator(100)],
    )
