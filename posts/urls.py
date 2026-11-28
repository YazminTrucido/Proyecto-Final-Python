from django.urls import path

from . import views

# "crear/" va antes que "<slug:slug>/" para que Django no confunda
# la palabra "crear" con el slug de un post.
urlpatterns = [
    path("", views.lista_posts, name="lista_posts"),
    path("posts/crear/", views.crear_post, name="crear_post"),
    path("posts/<slug:slug>/", views.detalle_post, name="detalle_post"),
    path("posts/<slug:slug>/editar/", views.editar_post, name="editar_post"),
    path("posts/<slug:slug>/eliminar/", views.eliminar_post, name="eliminar_post"),
]
