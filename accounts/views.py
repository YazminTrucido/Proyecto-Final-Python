from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import PerfilForm, RegistroUsuarioForm, UsuarioForm
from .models import Perfil


def registro(request):
    # Si ya inició sesión, no es necesario volver a registrarse.
    if request.user.is_authenticated:
        return redirect("lista_posts")

    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            Perfil.objects.create(user=usuario)
            login(request, usuario)
            messages.success(request, f"¡Bienvenida/o, {usuario.username}! Tu cuenta fue creada.")
            return redirect("lista_posts")
    else:
        form = RegistroUsuarioForm()

    return render(request, "accounts/registro.html", {"form": form})


@login_required
def perfil(request):
    # get_or_create evita errores con usuarios creados antes del modelo Perfil
    perfil_usuario, _ = Perfil.objects.get_or_create(user=request.user)
    mis_posts = request.user.posts.all()
    return render(request, "accounts/perfil.html", {
        "perfil": perfil_usuario,
        "mis_posts": mis_posts,
    })


@login_required
def editar_perfil(request):
    perfil_usuario, _ = Perfil.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form_usuario = UsuarioForm(request.POST, instance=request.user)
        form_perfil = PerfilForm(request.POST, request.FILES, instance=perfil_usuario)
        if form_usuario.is_valid() and form_perfil.is_valid():
            form_usuario.save()
            form_perfil.save()
            messages.success(request, "Tu perfil fue actualizado correctamente.")
            return redirect("perfil")
    else:
        form_usuario = UsuarioForm(instance=request.user)
        form_perfil = PerfilForm(instance=perfil_usuario)

    return render(request, "accounts/editar_perfil.html", {
        "form_usuario": form_usuario,
        "form_perfil": form_perfil,
    })
