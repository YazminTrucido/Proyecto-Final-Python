from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Perfil


class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Email")

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "form-control"

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Ya existe un usuario con ese email.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ["avatar", "biografia", "link_web"]
        labels = {
            "avatar": "Imagen de perfil",
            "biografia": "Biografía",
            "link_web": "Sitio web",
        }
        widgets = {
            "avatar": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "biografia": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "link_web": forms.URLInput(attrs={"class": "form-control", "placeholder": "https://..."}),
        }


class UsuarioForm(forms.ModelForm):
    """Permite cambiar nombre, apellido y email desde el perfil."""

    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
        labels = {"first_name": "Nombre", "last_name": "Apellido", "email": "Email"}
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }

    def clean_email(self):
        email = self.cleaned_data["email"]
        otros = User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk)
        if email and otros.exists():
            raise forms.ValidationError("Ya existe otro usuario con ese email.")
        return email
