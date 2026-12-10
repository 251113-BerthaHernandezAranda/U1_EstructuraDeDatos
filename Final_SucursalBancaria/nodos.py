"""
nodos.py
Nodos propios de la Sucursal Bancaria.
Son la unidad fundamental de memoria dinamica:
todo lo demas se construye enlazando estos nodos,
sin usar colecciones nativas de Python.
"""


class NodoSimple:
    """Nodo con un solo enlace: dato -> siguiente."""

    def __init__(self, dato, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente

    def __repr__(self):
        return "NodoSimple(" + str(self.dato) + ")"


class NodoDoble:
    """Nodo con dos enlaces: anterior <- dato -> siguiente."""

    def __init__(self, dato, siguiente=None, anterior=None):
        self.dato = dato
        self.siguiente = siguiente
        self.anterior = anterior

    def __repr__(self):
        return "NodoDoble(" + str(self.dato) + ")"
