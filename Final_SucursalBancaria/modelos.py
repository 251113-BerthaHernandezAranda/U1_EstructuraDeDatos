"""
modelos.py
Clases propias de la Sucursal Bancaria.
Cada clase es solo un registro con sus datos;
las estructuras que los guardan estan en estructuras.py
y el ordenamiento en ordenamiento.py.
"""


class Cliente:
    """Cliente en espera de atencion en ventanilla."""

    def __init__(self, id_cliente, nombre, tramite, prioridad, monto):
        self.id = id_cliente
        self.nombre = nombre
        self.tramite = tramite
        # Prioridad 1 = urgente, 5 = normal
        self.prioridad = prioridad
        self.monto = monto

    def __str__(self):
        return (
            "Cliente " + str(self.id) + " | " + self.nombre
            + " | " + self.tramite
            + " | prioridad " + str(self.prioridad)
            + " | $" + str(self.monto)
        )


class Expediente:
    """Expediente de credito activo de un cliente."""

    def __init__(self, id_expediente, cliente, tramite, monto, estado="Activo"):
        self.id = id_expediente
        self.cliente = cliente
        self.tramite = tramite
        self.monto = monto
        self.estado = estado
        # La prioridad se hereda del tramite para poder ordenar
        # por prioridad tambien en los reportes.
        self.prioridad = 3

    def __str__(self):
        return (
            "Exp. " + str(self.id) + " | " + self.cliente
            + " | " + self.tramite
            + " | $" + str(self.monto)
            + " | " + self.estado
        )


class Asesor:
    """Asesor o ejecutiva de la sucursal, en rotacion de turnos."""

    def __init__(self, nombre, ventanilla):
        self.nombre = nombre
        self.ventanilla = ventanilla

    def __str__(self):
        return self.nombre + " (ventanilla " + str(self.ventanilla) + ")"


class Transaccion:
    """Operacion ya cerrada, guardada en la bitacora historica."""

    def __init__(self, id_transaccion, descripcion, monto):
        self.id = id_transaccion
        self.descripcion = descripcion
        self.monto = monto

    def __str__(self):
        return (
            "Trans. " + str(self.id) + " | " + self.descripcion
            + " | $" + str(self.monto)
        )


class Remesa:
    """Lote de efectivo guardado en la boveda (pila LIFO)."""

    def __init__(self, id_remesa, descripcion, monto):
        self.id = id_remesa
        self.descripcion = descripcion
        self.monto = monto

    def __str__(self):
        return (
            "Remesa " + str(self.id) + " | " + self.descripcion
            + " | $" + str(self.monto)
        )
