import unicodedata

def limpiar_texto(texto, es_correo=False):
    """
    Limpia el texto eliminando acentos y caracteres especiales.
    Si es_correo=True, conserva '@', '.', '_', y '-'.
    """
    if not isinstance(texto, str):
        return texto

    # Caracteres permitidos extra solo para correos
    permitidos_extra = {'@', '.', '_', '-'} if es_correo else set()

    # Eliminar caracteres especiales no permitidos
    texto = ''.join(c for c in texto if c.isalnum() or c.isspace() or c in permitidos_extra)

    # Normalizar para eliminar acentos
    texto = unicodedata.normalize('NFKD', texto)
    texto = ''.join(c for c in texto if not unicodedata.combining(c))

    # Convertir a minúsculas
    return texto.lower()