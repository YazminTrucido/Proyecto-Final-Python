from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        # El autor NO está en el formulario: se asigna en la view con request.user.
        fields = ["titulo", "contenido", "imagen", "estado"]
        labels = {
            "titulo": "Título",
            "contenido": "Contenido",
            "imagen": "Imagen (opcional)",
            "estado": "Estado",
        }
        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Escribe el título del post",
            }),
            "contenido": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Escribe el contenido del post",
                "rows": 8,
            }),
            "imagen": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "estado": forms.Select(attrs={"class": "form-select"}),
        }
