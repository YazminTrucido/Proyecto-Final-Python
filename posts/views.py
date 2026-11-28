from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def posts_visibles(usuario):
    """Publicados para todos; los borradores solo los ve su autor."""
    if usuario.is_authenticated:
        return Post.objects.filter(Q(estado="publicado") | Q(autor=usuario))
    return Post.objects.filter(estado="publicado")


def lista_posts(request):
    busqueda = request.GET.get("q", "").strip()
    posts = posts_visibles(request.user).select_related("autor")

    if busqueda:
        # Q permite combinar condiciones: título O contenido.
        # icontains = "contiene", sin importar mayúsculas o minúsculas.
        posts = posts.filter(
            Q(titulo__icontains=busqueda) | Q(contenido__icontains=busqueda)
        )

    return render(request, "posts/lista_posts.html", {
        "posts": posts,
        "busqueda": busqueda,
    })


def detalle_post(request, slug):
    post = get_object_or_404(posts_visibles(request.user), slug=slug)
    return render(request, "posts/detalle_post.html", {"post": post})


@login_required
def crear_post(request):
    if request.method == "POST":
        # request.FILES trae la imagen, sino la imagen nunca llega.
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.save()
            messages.success(request, "El post fue creado correctamente.")
            return redirect(post.get_absolute_url())
    else:
        form = PostForm()

    return render(request, "posts/post_form.html", {
        "form": form,
        "titulo_pagina": "Crear post",
        "texto_boton": "Publicar",
    })


@login_required
def editar_post(request, slug):
    # Solo el autor puede editar su post: si no es suyo, responde 404.
    post = get_object_or_404(Post, slug=slug, autor=request.user)

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "El post fue actualizado correctamente.")
            return redirect(post.get_absolute_url())
    else:
        form = PostForm(instance=post)

    return render(request, "posts/post_form.html", {
        "form": form,
        "post": post,
        "titulo_pagina": "Editar post",
        "texto_boton": "Guardar cambios",
    })


@login_required
def eliminar_post(request, slug):
    post = get_object_or_404(Post, slug=slug, autor=request.user)

    if request.method == "POST":
        post.delete()
        messages.success(request, "El post fue eliminado correctamente.")
        return redirect("lista_posts")

    return render(request, "posts/confirmar_eliminar.html", {"post": post})
