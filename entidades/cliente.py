class Cliente:
    from datetime import datetime

    def __init__(self, nombre_cliente: str, fecha:datetime):
        self.cliente = nombre_cliente
        self.fecha = fecha