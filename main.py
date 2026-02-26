from entidades.recibo import Recibo
from entidades.articulos import Articulos
from entidades.cliente import Cliente
from datetime import datetime

nombre_cliente = Cliente("Rogelio", datetime.now())

articulo1 = Articulos("carne", 4, 40)
articulo2 = Articulos("Apio", 2, 10)
articulo3 = Articulos("Monster", 10, 45)
articulo4 = Articulos("Tomate", 5, 15)

Articulos = Recibo (print, Articulos * Recibo)

