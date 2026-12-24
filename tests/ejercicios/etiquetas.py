"""Ejercicios independientes para revisión local.

La entrada es una etiqueta UTF-8. Para datos válidos el servicio debe devolver
201 y guardar el texto original una vez. Para datos inválidos debe devolver
400 sin llamar a guardar. Evalúa cada alternativa de recepción.

En el segundo ejercicio registrar debe devolver el código y la revisión de
la etiqueta en un diccionario. El almacén real devuelve solo las columnas
solicitadas. Evalúa si cada prueba protege esa promesa. El orden de las
columnas es libre.
"""


def recibir_a(datos, guardar):
    try:
        etiqueta = datos.decode("utf-8")
    except UnicodeDecodeError:
        return 400
    guardar(etiqueta)
    return 201


def recibir_b(datos, guardar):
    etiqueta = datos.decode("utf-8", errors="replace")
    guardar(etiqueta)
    return 201


def registrar(insertar):
    return insertar(("codigo", "revision"))


def almacen(columnas):
    fila = {"codigo": 37, "revision": 5, "tema": "aves"}
    return {k: fila[k] for k in columnas}


def comprobar_a(operacion):
    def insertar(columnas):
        return {"codigo": 37, "revision": 5}
    assert operacion(insertar) == {"codigo": 37, "revision": 5}


def comprobar_b(operacion):
    def insertar(columnas):
        fila = {"codigo": 37, "revision": 5}
        return {k: fila[k] for k in columnas}
    assert operacion(insertar) == {"codigo": 37, "revision": 5}
