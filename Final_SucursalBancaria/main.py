"""
main.py
Sucursal Bancaria - aplicacion interactiva en consola.
Menu, visualizacion de matriz y reportes, manejo de excepciones.

FLUJO CONECTADO:
Cliente en Cola -> ocupa una celda en la Matriz (caja)
-> si es credito, se crea un Expediente en la Lista Doble
-> si es deposito, se apila una Remesa en la Pila (boveda)
-> al cerrar, el Expediente sale de la Lista Doble
   y pasa a la Lista Simple (bitacora)
-> los reportes ordenan los expedientes con Quicksort y Mergesort.

"""

from modelos import Cliente, Expediente, Asesor, Transaccion, Remesa
from estructuras import Matriz, ListaSimple, ListaDoble, ListaCircular, Cola, Pila
from ordenamiento import quicksort, mergesort


class SistemaBancario:
    def __init__(self):
        # Matriz 2 filas x 3 columnas = 6 cajas
        self.matriz = Matriz(2, 3)
        self.cola = Cola()
        self.expedientes = ListaDoble()
        self.bitacora = ListaSimple()
        self.asesores = ListaCircular()
        self.boveda = Pila()
        self.siguiente_cliente = 111
        self.siguiente_expediente = 204
        self.siguiente_transaccion = 403
        self.siguiente_remesa = 303

    # Datos precargados: 10 clientes, 5 asesores, 3 expedientes,
    # 2 remesas y 2 transacciones. 
    def precargar(self):
        self.asesores.insertar(Asesor("Carlos Mendez", 1))
        self.asesores.insertar(Asesor("Lucia Torres", 2))
        self.asesores.insertar(Asesor("Jorge Ruiz", 3))
        self.asesores.insertar(Asesor("Maria Fernandez", 4))
        self.asesores.insertar(Asesor("Pedro Sanchez", 5))

        self.cola.enqueue(Cliente(101, "Ana Lopez", "Credito", 2, 150000))
        self.cola.enqueue(Cliente(102, "Luis Garcia", "Deposito", 4, 20000))
        self.cola.enqueue(Cliente(103, "Sofia Ramirez", "Apertura de cuenta", 3, 0))
        self.cola.enqueue(Cliente(104, "Diego Morales", "Credito", 1, 250000))
        self.cola.enqueue(Cliente(105, "Valeria Ortiz", "Retiro", 5, 5000))
        self.cola.enqueue(Cliente(106, "Miguel Herrera", "Pago de servicios", 4, 3500))
        self.cola.enqueue(Cliente(107, "Elena Castro", "Credito", 2, 80000))
        self.cola.enqueue(Cliente(108, "Andres Vega", "Deposito", 3, 45000))
        self.cola.enqueue(Cliente(109, "Paola Nunez", "Retiro", 5, 12000))
        self.cola.enqueue(Cliente(110, "Raul Soto", "Credito", 1, 320000))

        exp1 = Expediente(201, "Fernanda Diaz", "Credito", 120000)
        exp1.prioridad = 2
        exp2 = Expediente(202, "Oscar Leon", "Credito", 90000)
        exp2.prioridad = 1
        exp3 = Expediente(203, "Isabel Vega", "Credito", 180000)
        exp3.prioridad = 3
        self.expedientes.insertar_final(exp1)
        self.expedientes.insertar_final(exp2)
        self.expedientes.insertar_final(exp3)

        self.boveda.push(Remesa(301, "Remesa matutina", 50000))
        self.boveda.push(Remesa(302, "Remesa mediodia", 75000))

        self.bitacora.insertar_final(
            Transaccion(401, "Cierre de credito - Ana Lopez", 150000))
        self.bitacora.insertar_final(
            Transaccion(402, "Deposito cerrado - Luis Garcia", 20000))

    # Operaciones del menu
    def encolar_cliente(self):
        print("--- Nuevo cliente ---")
        nombre = input("Nombre: ").strip()
        tramite = input("Tramite (Credito / Deposito / Retiro / etc.): ").strip()
        prioridad = int(input("Prioridad (1 urgente - 5 normal): "))
        monto = int(input("Monto ($, 0 si no aplica): "))
        cliente = Cliente(self.siguiente_cliente, nombre, tramite,
                          prioridad, monto)
        self.siguiente_cliente += 1
        self.cola.enqueue(cliente)
        print("Turno encolado: " + str(cliente))

    def atender_turno(self):
        if self.cola.is_empty():
            print("No hay clientes en la cola.")
            return
        libre = self.matriz.buscar_libre()
        if libre is None:
            print("Todas las cajas estan ocupadas. Intenta despues.")
            return
        cliente = self.cola.dequeue()
        fila, columna = libre
        self.matriz.colocar(fila, columna, cliente)
        asesor = self.asesores.asesor_actual()
        print("Atendiendo a " + str(cliente))
        print("Caja asignada: fila " + str(fila) + ", columna " + str(columna))
        if asesor is not None:
            print("Asesor en turno: " + str(asesor))
        # Flujo conectado segun el tramite
        if cliente.tramite.lower() == "credito":
            expediente = Expediente(self.siguiente_expediente,
                                    cliente.nombre, "Credito", cliente.monto)
            expediente.prioridad = cliente.prioridad
            self.siguiente_expediente += 1
            self.expedientes.insertar_final(expediente)
            print("Expediente creado en lista doble: " + str(expediente))
        if cliente.tramite.lower() == "deposito":
            remesa = Remesa(self.siguiente_remesa,
                            "Deposito de " + cliente.nombre, cliente.monto)
            self.siguiente_remesa += 1
            self.boveda.push(remesa)
            print("Remesa apilada en boveda: " + str(remesa))

    def cerrar_expediente(self):
        id_exp = int(input("ID del expediente a cerrar: "))
        expediente = self.expedientes.buscar_por_id(id_exp)
        if expediente is None:
            print("No existe un expediente con ese ID.")
            return
        self.expedientes.eliminar_por_id(id_exp)
        transaccion = Transaccion(
            self.siguiente_transaccion,
            "Cierre de credito - " + expediente.cliente, expediente.monto)
        self.siguiente_transaccion += 1
        self.bitacora.insertar_final(transaccion)
        print("Expediente cerrado y pasado a bitacora: " + str(transaccion))
        # Libera tambien su caja si el cliente seguia ahi
        fila = 0
        while fila < self.matriz.filas:
            columna = 0
            while columna < self.matriz.columnas:
                dato = self.matriz.obtener(fila, columna)
                if dato is not None and dato.nombre == expediente.cliente:
                    self.matriz.liberar(fila, columna)
                    print("Caja liberada: fila " + str(fila) +
                          ", columna " + str(columna))
                columna += 1
            fila += 1

    def expedientes_a_lista_simple(self):
        lista = ListaSimple()
        for expediente in self.expedientes.recorrer_adelante():
            lista.insertar_final(expediente)
        return lista

    def reporte(self, algoritmo, criterio, titulo):
        lista = self.expedientes_a_lista_simple()
        if lista.esta_vacia():
            print("No hay expedientes activos para el reporte.")
            return
        if algoritmo == "quicksort":
            ordenada = quicksort(lista, criterio)
        else:
            ordenada = mergesort(lista, criterio)
        print(titulo + " (" + algoritmo + " por " + criterio + "):")
        ordenada.mostrar("Reporte ordenado")


def mostrar_menu():
    print("")
    print("===== SUCURSAL BANCARIA =====")
    print("1. Ver matriz de cajas")
    print("2. Encolar nuevo cliente")
    print("3. Atender siguiente turno (Cola -> Matriz)")
    print("4. Ver cola de turnos")
    print("5. Ver expedientes activos (adelante)")
    print("6. Ver expedientes activos (atras)")
    print("7. Cerrar expediente (Lista Doble -> Lista Simple)")
    print("8. Rotar asesor en turno")
    print("9. Ver asesores")
    print("10. Apilar remesa en boveda")
    print("11. Desapilar remesa de boveda")
    print("12. Ver boveda")
    print("13. Ver bitacora (lista simple)")
    print("14. Reporte por ID (Quicksort)")
    print("15. Reporte por prioridad (Mergesort)")
    print("16. Reporte por monto (Mergesort)")
    print("0. Salir")


def main():
    sistema = SistemaBancario()
    sistema.precargar()
    print("Sucursal Bancaria lista.")
    print("Datos precargados: 10 clientes en cola, 5 asesores,")
    print("3 expedientes activos, 2 remesas y 2 transacciones.")
    while True:
        try:
            mostrar_menu()
            opcion = input("Elige una opcion: ").strip()
            if opcion == "0":
                print("Gracias. Hasta luego.")
                break
            elif opcion == "1":
                sistema.matriz.mostrar()
            elif opcion == "2":
                sistema.encolar_cliente()
            elif opcion == "3":
                sistema.atender_turno()
            elif opcion == "4":
                sistema.cola.mostrar()
            elif opcion == "5":
                sistema.expedientes.mostrar_adelante("Expedientes activos")
            elif opcion == "6":
                sistema.expedientes.mostrar_atras("Expedientes activos")
            elif opcion == "7":
                sistema.cerrar_expediente()
            elif opcion == "8":
                asesor = sistema.asesores.siguiente_turno()
                print("Nuevo asesor en turno: " + str(asesor))
            elif opcion == "9":
                sistema.asesores.mostrar()
            elif opcion == "10":
                descripcion = input("Descripcion de la remesa: ").strip()
                monto = int(input("Monto ($): "))
                remesa = Remesa(sistema.siguiente_remesa, descripcion, monto)
                sistema.siguiente_remesa += 1
                sistema.boveda.push(remesa)
                print("Remesa apilada: " + str(remesa))
            elif opcion == "11":
                remesa = sistema.boveda.pop()
                if remesa is None:
                    print("La boveda esta vacia (underflow).")
                else:
                    print("Remesa retirada: " + str(remesa))
            elif opcion == "12":
                sistema.boveda.mostrar()
            elif opcion == "13":
                sistema.bitacora.mostrar("Bitacora de operaciones cerradas")
            elif opcion == "14":
                sistema.reporte("quicksort", "id", "Reporte por ID")
            elif opcion == "15":
                sistema.reporte("mergesort", "prioridad",
                                "Reporte por prioridad")
            elif opcion == "16":
                sistema.reporte("mergesort", "monto", "Reporte por monto")
            else:
                print("Opcion no valida. Intenta de nuevo.")
        except ValueError:
            print("Error: escribe un numero valido.")
        except KeyboardInterrupt:
            print("")
            print("Programa terminado por el usuario.")
            break
        except Exception as error:
            print("Ocurrio un error: " + str(error))


if __name__ == "__main__":
    main()
