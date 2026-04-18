from canciones.models import Cancion


def obtener_todas():
    return Cancion.objects.all().order_by('-id')


def crear_cancion(datos):
    return Cancion.objects.create(
        titulo=datos.get('titulo'),
        artista=datos.get('artista'),
        popularidad=datos.get('popularidad')
    )


def actualizar_cancion(id, datos):
    cancion = Cancion.objects.get(id=id)

    cancion.titulo = datos.get('titulo')
    cancion.artista = datos.get('artista')
    cancion.popularidad = datos.get('popularidad')

    cancion.save()

    return cancion


def eliminar_cancion(id):
    """
    Elimina una canción por ID
    """
    cancion = Cancion.objects.get(id=id)
    cancion.delete()