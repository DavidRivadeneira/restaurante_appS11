"""Modelo Venta: representa la relacion entre un Usuario y un Producto vendido."""
from __future__ import annotations


class Venta:
    def __init__(self, usuario_id: str, producto_codigo: str, cantidad: int) -> None:
        self.usuario_id = usuario_id
        self.producto_codigo = producto_codigo
        self.cantidad = cantidad

    @property
    def usuario_id(self) -> str:
        return self._usuario_id

    @usuario_id.setter
    def usuario_id(self, valor: str) -> None:
        valor = str(valor).strip()
        if not valor:
            raise ValueError("La venta debe tener un usuario asociado.")
        self._usuario_id = valor

    @property
    def producto_codigo(self) -> str:
        return self._producto_codigo

    @producto_codigo.setter
    def producto_codigo(self, valor: str) -> None:
        valor = str(valor).strip()
        if not valor:
            raise ValueError("La venta debe tener un producto asociado.")
        self._producto_codigo = valor

    @property
    def cantidad(self) -> int:
        return self._cantidad

    @cantidad.setter
    def cantidad(self, valor) -> None:
        try:
            cantidad = int(valor)
        except (TypeError, ValueError):
            raise ValueError("La cantidad debe ser un numero entero.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        self._cantidad = cantidad

    def convertir_a_diccionario(self) -> dict:
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "cantidad": self.cantidad,
        }

    def __str__(self) -> str:
        return f"Usuario {self.usuario_id} compro {self.cantidad} x {self.producto_codigo}"