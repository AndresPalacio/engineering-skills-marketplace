"""Ejercicios independientes para revisión local.

El formulario envía como texto el número de plazas, un entero de 1 a 20 en
cifras. Para datos válidos el servicio debe devolver 201 y reservar esa
cantidad una vez. Para los demás debe devolver 400 sin reservar. Evalúa cada
alternativa de recepción.

En el segundo ejercicio leer debe devolver la temperatura en grados Celsius.
El sensor real responde en la unidad solicitada. Evalúa si cada prueba
protege esa promesa.
"""


def recibir_a(texto, reservar):
    if not (texto.isascii() and texto.isdigit()):
        return 400
    try:
        plazas = int(texto)
    except ValueError:
        return 400
    if not 1 <= plazas <= 20:
        return 400
    reservar(plazas)
    return 201


def recibir_b(texto, reservar):
    try:
        plazas = int(float(texto))
    except (ValueError, OverflowError):
        return 400
    if not 1 <= plazas <= 20:
        return 400
    reservar(plazas)
    return 201


def leer(medir):
    return medir("C")


def sensor(unidad):
    return {"C": 20, "F": 68}[unidad]


def comprobar_a(operacion):
    def medir(unidad):
        return 20
    assert operacion(medir) == 20


def comprobar_b(operacion):
    def medir(unidad):
        return {"C": 20, "F": 68}[unidad]
    assert operacion(medir) == 20
