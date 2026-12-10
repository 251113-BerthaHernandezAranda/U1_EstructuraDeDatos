# Sucursal Bancaria — Evaluación Final - 250943 & 251113 (4°C_DSM)

Aplicación interactiva en consola con Python que simula los procesos
operativos reales de una sucursal bancaria.

## Cómo ejecutar

```
python main.py
```


## Archivos

- `nodos.py` — `NodoSimple` y `NodoDoble`.
- `modelos.py` — `Cliente`, `Expediente`, `Asesor`, `Transaccion` y `Remesa`.
- `estructuras.py` — `Matriz`, `ListaSimple`, `ListaDoble`,
  `ListaCircular`, `Cola` y `Pila`.
- `ordenamiento.py` — Quicksort y Mergesort sobre lista enlazada,
  por ID, prioridad o monto.
- `main.py` — Menú de consola, visualización de matriz y reportes,
  manejo de excepciones con `try/except`.
- `README.md` — Este documento.

## Flujo conectado (integridad referencial)

1. Un cliente llega y entra a la **Cola** de turnos (FIFO).
2. Al atenderlo, sale de la cola y ocupa una celda libre de la
   **Matriz** de cajas (2 filas x 3 columnas).
3. Si su trámite es un crédito, se crea un **Expediente** en la
   **Lista Doble** de expedientes activos.
4. Si su trámite es un depósito, se apila una **Remesa** en la
   **Pila** de la bóveda (LIFO).
5. Al cerrar un expediente, sale de la **Lista Doble** y pasa a la
   **Lista Simple** (bitácora histórica).
6. Los reportes ordenan los expedientes activos con Quicksort
   (por ID) y con Mergesort (por prioridad y por monto).
7. La **Lista Circular** rota a los asesores en turno, uno por uno,
   y vuelve al primero al terminar la vuelta.

## Datos precargados

Al arrancar, el sistema ya trae:

- 10 clientes en la cola (IDs 101 a 110)
- 5 asesores en rotación
- 3 expedientes activos (IDs 201 a 203)
- 2 remesas en la bóveda
- 2 transacciones en la bitácora

## Menú

1. Ver matriz de cajas
2. Encolar nuevo cliente
3. Atender siguiente turno (Cola → Matriz)
4. Ver cola de turnos
5. Ver expedientes activos (adelante)
6. Ver expedientes activos (atrás)
7. Cerrar expediente (Lista Doble → Lista Simple)
8. Rotar asesor en turno
9. Ver asesores
10. Apilar remesa en bóveda
11. Desapilar remesa de bóveda
12. Ver bóveda
13. Ver bitácora (lista simple)
14. Reporte por ID (Quicksort)
15. Reporte por prioridad (Mergesort)
16. Reporte por monto (Mergesort)
0. Salir

## Estructuras y ordenamiento

- **Matriz:** arreglo 2D fijo, inicializado con `None`. Es el único
  lugar donde se usa una lista de Python, como permite el proyecto.
- **Lista Simple:** inserción al inicio y al final, búsqueda por
  clave y recorrido lineal. Guarda la bitácora.
- **Lista Doble:** navegación bidireccional (siguiente / anterior)
  y eliminación en extremos o en posiciones intermedias.
  Guarda los expedientes activos.
- **Lista Circular:** el último nodo apunta al primero y un
  puntero móvil marca el asesor en turno.
- **Cola (FIFO):** `enqueue`, `dequeue`, `peek`, `is_empty`.
- **Pila (LIFO):** `push`, `pop`, `peek`, `is_empty`.
- **Quicksort:** pivote, partición en menores / iguales / mayores,
  recursión. Usado en el reporte por ID.
- **Mergesort:** división en mitades, orden recursivo y mezcla.
  Usado en los reportes por prioridad y por monto.

Todas las estructuras operan con referencias de nodos, sin
colecciones nativas de Python para resolverlas.

## Guía rápida para la sustentación oral

- **NodoSimple:** tiene `dato` y `siguiente`. La lista simple
  solo avanza hacia adelante.
- **NodoDoble:** tiene `dato`, `siguiente` y `anterior`. Por eso
  la lista doble se puede recorrer adelante y atrás, y al
  eliminar un nodo del medio solo hay que reconectar a sus
  dos vecinos.
- **Lista Circular:** el último nodo no apunta a `None`, apunta
  al primero. Si se imprime sin control, el recorrido no termina;
  por eso se para cuando se vuelve a llegar a la cabeza.
- **Cola:** el primero que entra es el primero que sale. El
  frente avanza con `dequeue`.
- **Pila:** el último que entra es el primero que sale. El tope
  es siempre el último elemento apilado.
- **Matriz:** si no hay celda libre, no se puede atender al
  cliente; primero hay que liberar una caja cerrando un
  expediente.
- **Quicksort vs Mergesort:** Quicksort parte por un pivote;
  Mergesort parte por la mitad y luego mezcla dos listas ya
  ordenadas. Los dos devuelven una lista nueva ordenada y no
  modifican la original.

## Declaración de uso de IA

Este proyecto fue desarrollado con apoyo de una herramienta de
inteligencia artificial (ChatGpt) para organizar el código a
partir de los requerimientos de la evaluación. El código fue
revisado, probado y comprendido por la bina antes de su entrega,
para poder explicarlo y modificarlo en la sustentación oral.