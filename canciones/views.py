from django.shortcuts import render, redirect, get_object_or_404
from canciones.services.song_service import (
    obtener_todas,
    crear_cancion,
    actualizar_cancion,
    eliminar_cancion
)
from .forms import CancionForm
from .models import Cancion


def index(request):
    canciones = obtener_todas()
    return render(request, 'index.html', {'canciones': canciones})


def crear(request):
    if request.method == 'POST':
        form = CancionForm(request.POST)

        if form.is_valid():
            crear_cancion(form.cleaned_data)
            return redirect('index')
    else:
        form = CancionForm()

    return render(request, 'canciones_form.html', {'form': form})


def editar(request, id):
    cancion = get_object_or_404(Cancion, id=id)

    if request.method == 'POST':
        form = CancionForm(request.POST)

        if form.is_valid():
            actualizar_cancion(id, form.cleaned_data)
            return redirect('index')
    else:
        form = CancionForm(instance=cancion)

    return render(request, 'canciones_form.html', {'form': form})


def eliminar(request, id):
    if request.method == 'POST':
        eliminar_cancion(id)

    return redirect('index')