from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Post(models.Model):
    ESTADOS = [
        ("borrador", "Borrador"),
        ("publicado", "Publicado"),
    ]

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="publicado")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    imagen = models.ImageField(upload_to="posts/", null=True, blank=True)

    class Meta:
        ordering = ["-fecha_creacion"]

    def save(self, *args, **kwargs):
        # Si el post todavía no tiene slug, lo armamos a partir del título.
        # Si ya existe otro post con el mismo slug, le agregamos -2, -3, etc.
        if not self.slug:
            base = slugify(self.titulo) or "post"
            slug = base
            numero = 2
            while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{numero}"
                numero += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("detalle_post", kwargs={"slug": self.slug})

    def __str__(self):
        return self.titulo
