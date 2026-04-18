from canciones.models import Cancion


def obtener_todas():
    """
    Retorna todas las canciones ordenadas por ID descendente
    """
    return Cancion.objects.all().order_by('-id')