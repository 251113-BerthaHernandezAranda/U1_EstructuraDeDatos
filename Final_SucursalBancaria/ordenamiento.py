"""
ordenamiento.py
Dos algoritmos propios sobre ListaSimple, sin ordenamiento nativo:
Quicksort y Mergesort.
Ambos reciben una ListaSimple y un criterio ("id", "prioridad"
o "monto") y devuelven una NUEVA ListaSimple ordenada.
La lista original no se modifica.
"""

from estructuras import ListaSimple


def clave(dato, criterio):
    if criterio == "prioridad":
        return dato.prioridad
    if criterio == "monto":
        return dato.monto
    return dato.id


# Quicksort sobre lista enlazada
# Pivote = primer dato.
def quicksort(lista, criterio="id"):
    if lista.esta_vacia() or lista.tamano <= 1:
        return lista.copiar()

    pivote = lista.cabeza.dato
    clave_pivote = clave(pivote, criterio)

    menores = ListaSimple()
    iguales = ListaSimple()
    mayores = ListaSimple()

    actual = lista.cabeza
    while actual is not None:
        valor = clave(actual.dato, criterio)
        if valor < clave_pivote:
            menores.insertar_final(actual.dato)
        elif valor > clave_pivote:
            mayores.insertar_final(actual.dato)
        else:
            iguales.insertar_final(actual.dato)
        actual = actual.siguiente

    resultado = quicksort(menores, criterio)
    resultado.concatenar(iguales)
    resultado.concatenar(quicksort(mayores, criterio))
    return resultado


# Mergesort sobre lista enlazada
# Se divide la lista en dos mitades, se ordena cada mitad y se mezclan en orden.
def dividir(lista):
    mitad = lista.tamano // 2
    izquierda = ListaSimple()
    derecha = ListaSimple()
    actual = lista.cabeza
    contador = 0
    while actual is not None:
        if contador < mitad:
            izquierda.insertar_final(actual.dato)
        else:
            derecha.insertar_final(actual.dato)
        contador += 1
        actual = actual.siguiente
    return izquierda, derecha


def mezclar(izquierda, derecha, criterio):
    resultado = ListaSimple()
    nodo_a = izquierda.cabeza
    nodo_b = derecha.cabeza
    while nodo_a is not None and nodo_b is not None:
        if clave(nodo_a.dato, criterio) <= clave(nodo_b.dato, criterio):
            resultado.insertar_final(nodo_a.dato)
            nodo_a = nodo_a.siguiente
        else:
            resultado.insertar_final(nodo_b.dato)
            nodo_b = nodo_b.siguiente
    while nodo_a is not None:
        resultado.insertar_final(nodo_a.dato)
        nodo_a = nodo_a.siguiente
    while nodo_b is not None:
        resultado.insertar_final(nodo_b.dato)
        nodo_b = nodo_b.siguiente
    return resultado


def mergesort(lista, criterio="id"):
    if lista.esta_vacia() or lista.tamano <= 1:
        return lista.copiar()
    izquierda, derecha = dividir(lista)
    izquierda_ordenada = mergesort(izquierda, criterio)
    derecha_ordenada = mergesort(derecha, criterio)
    return mezclar(izquierda_ordenada, derecha_ordenada, criterio)
