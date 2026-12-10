"""
estructuras.py
Matriz, ListaSimple, ListaDoble, ListaCircular, Pila y Cola.
Todo funciona con referencias de NodoSimple y NodoDoble.
La matriz es el unico lugar donde se usa una lista de Python,
porque el proyecto lo permite para el arreglo 2D fijo.
"""

from nodos import NodoSimple, NodoDoble


# Matriz bidimensional (cajas y ejecutivos de la sucursal)
class Matriz:
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        # Arreglo 2D fijo, inicializado con None.
        self.datos = [[None for _ in range(columnas)] for _ in range(filas)]

    def posicion_valida(self, fila, columna):
        return 0 <= fila < self.filas and 0 <= columna < self.columnas

    def colocar(self, fila, columna, dato):
        if not self.posicion_valida(fila, columna):
            return False
        if self.datos[fila][columna] is not None:
            return False
        self.datos[fila][columna] = dato
        return True

    def obtener(self, fila, columna):
        if not self.posicion_valida(fila, columna):
            return None
        return self.datos[fila][columna]

    def liberar(self, fila, columna):
        if not self.posicion_valida(fila, columna):
            return None
        dato = self.datos[fila][columna]
        self.datos[fila][columna] = None
        return dato

    def buscar_libre(self):
        fila = 0
        while fila < self.filas:
            columna = 0
            while columna < self.columnas:
                if self.datos[fila][columna] is None:
                    return (fila, columna)
                columna += 1
            fila += 1
        return None

    def esta_llena(self):
        return self.buscar_libre() is None

    def mostrar(self):
        print("Matriz de cajas (filas x columnas):")
        fila = 0
        while fila < self.filas:
            texto = "Fila " + str(fila) + ": "
            columna = 0
            while columna < self.columnas:
                dato = self.datos[fila][columna]
                if dato is None:
                    texto += "[ libre ] "
                else:
                    texto += "[ " + str(dato.nombre) + " ] "
                columna += 1
            print(texto)
            fila += 1


# Lista Simplemente Enlazada (bitacora historica)
class ListaSimple:
    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = NodoSimple(dato, self.cabeza)
        self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo
        self.tamano += 1

    def buscar_por_id(self, id_buscado):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id == id_buscado:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar_por_id(self, id_buscado):
        if self.cabeza is None:
            return False
        if self.cabeza.dato.id == id_buscado:
            self.cabeza = self.cabeza.siguiente
            self.tamano -= 1
            return True
        anterior = self.cabeza
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.dato.id == id_buscado:
                anterior.siguiente = actual.siguiente
                self.tamano -= 1
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    def recorrer(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente

    def copiar(self):
        copia = ListaSimple()
        actual = self.cabeza
        while actual is not None:
            copia.insertar_final(actual.dato)
            actual = actual.siguiente
        return copia

    def concatenar(self, otra):
        actual = otra.cabeza
        while actual is not None:
            self.insertar_final(actual.dato)
            actual = actual.siguiente

    def mostrar(self, titulo="Lista simple"):
        print(titulo + " (" + str(self.tamano) + " registros):")
        if self.cabeza is None:
            print("  (vacia)")
            return
        for dato in self.recorrer():
            print("  - " + str(dato))


# Lista Doblemente Enlazada (expedientes de credito activos)
class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = NodoDoble(dato, self.cabeza, None)
        if self.cabeza is None:
            self.cola = nuevo
        else:
            self.cabeza.anterior = nuevo
        self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, dato):
        nuevo = NodoDoble(dato, None, self.cola)
        if self.cola is None:
            self.cabeza = nuevo
        else:
            self.cola.siguiente = nuevo
        self.cola = nuevo
        self.tamano += 1

    def buscar_por_id(self, id_buscado):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id == id_buscado:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar_por_id(self, id_buscado):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id == id_buscado:
                if actual.anterior is not None:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente
                if actual.siguiente is not None:
                    actual.siguiente.anterior = actual.anterior
                else:
                    self.cola = actual.anterior
                self.tamano -= 1
                return True
            actual = actual.siguiente
        return False

    def eliminar_inicio(self):
        if self.cabeza is None:
            return None
        dato = self.cabeza.dato
        self.cabeza = self.cabeza.siguiente
        if self.cabeza is not None:
            self.cabeza.anterior = None
        else:
            self.cola = None
        self.tamano -= 1
        return dato

    def eliminar_final(self):
        if self.cola is None:
            return None
        dato = self.cola.dato
        self.cola = self.cola.anterior
        if self.cola is not None:
            self.cola.siguiente = None
        else:
            self.cabeza = None
        self.tamano -= 1
        return dato

    def recorrer_adelante(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente

    def recorrer_atras(self):
        actual = self.cola
        while actual is not None:
            yield actual.dato
            actual = actual.anterior

    def mostrar_adelante(self, titulo="Lista doble"):
        print(titulo + " adelante (" + str(self.tamano) + " registros):")
        if self.cabeza is None:
            print("  (vacia)")
            return
        for dato in self.recorrer_adelante():
            print("  - " + str(dato))

    def mostrar_atras(self, titulo="Lista doble"):
        print(titulo + " atras (" + str(self.tamano) + " registros):")
        if self.cola is None:
            print("  (vacia)")
            return
        for dato in self.recorrer_atras():
            print("  - " + str(dato))


# Lista Circular (rotacion de asesores en turno)
class ListaCircular:
    def __init__(self):
        self.cabeza = None
        self.actual = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def insertar(self, dato):
        nuevo = NodoSimple(dato)
        if self.cabeza is None:
            nuevo.siguiente = nuevo
            self.cabeza = nuevo
            self.actual = nuevo
        else:
            ultimo = self.cabeza
            while ultimo.siguiente is not self.cabeza:
                ultimo = ultimo.siguiente
            ultimo.siguiente = nuevo
            nuevo.siguiente = self.cabeza
        self.tamano += 1

    def asesor_actual(self):
        if self.actual is None:
            return None
        return self.actual.dato

    def siguiente_turno(self):
        if self.actual is None:
            return None
        self.actual = self.actual.siguiente
        return self.actual.dato

    def mostrar(self, titulo="Asesores en turno"):
        print(titulo + " (" + str(self.tamano) + " asesores):")
        if self.cabeza is None:
            print("  (vacia)")
            return
        actual = self.cabeza
        while True:
            marca = "  <-- turno actual" if actual is self.actual else ""
            print("  - " + str(actual.dato) + marca)
            actual = actual.siguiente
            if actual is self.cabeza:
                break


# Cola FIFO (turnos en ventanilla)
class Cola:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def is_empty(self):
        return self.frente is None

    def enqueue(self, dato):
        nuevo = NodoSimple(dato)
        if self.final is None:
            self.frente = nuevo
        else:
            self.final.siguiente = nuevo
        self.final = nuevo
        self.tamano += 1

    def dequeue(self):
        if self.frente is None:
            return None
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return dato

    def peek(self):
        if self.frente is None:
            return None
        return self.frente.dato

    def mostrar(self, titulo="Cola de turnos"):
        print(titulo + " (" + str(self.tamano) + " en espera):")
        if self.frente is None:
            print("  (vacia)")
            return
        actual = self.frente
        posicion = 1
        while actual is not None:
            print("  " + str(posicion) + ". " + str(actual.dato))
            actual = actual.siguiente
            posicion += 1


# ------------------------------------------------------------------
# Pila LIFO (boveda / remesas y deshacer)
# ------------------------------------------------------------------
class Pila:
    def __init__(self):
        self.tope = None
        self.tamano = 0

    def is_empty(self):
        return self.tope is None

    def push(self, dato):
        nuevo = NodoSimple(dato, self.tope)
        self.tope = nuevo
        self.tamano += 1

    def pop(self):
        if self.tope is None:
            return None
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self.tamano -= 1
        return dato

    def peek(self):
        if self.tope is None:
            return None
        return self.tope.dato

    def mostrar(self, titulo="Pila de boveda"):
        print(titulo + " (" + str(self.tamano) + " remesas):")
        if self.tope is None:
            print("  (vacia)")
            return
        actual = self.tope
        while actual is not None:
            print("  - " + str(actual.dato))
            actual = actual.siguiente
