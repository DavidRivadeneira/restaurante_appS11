"""Modelo Producto: representa cada producto del restaurante con su stock."""
from __future__ import annotations


class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, stock: int) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        valor = str(valor).strip()
        if not valor:
            raise ValueError("El codigo del producto no puede estar vacio.")
        self._codigo = valor

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        valor = str(valor).strip()
        if not valor:
            raise ValueError("El nombre del producto no puede estar vacio.")
        self._nombre = valor

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor) -> None:
        try:
            precio = float(valor)
        except (TypeError, ValueError):
            raise ValueError("El precio debe ser un numero valido.")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = precio

    @property
    def stock(self) -> int:
        return self._stock

    @stock.setter
    def stock(self, valor) -> None:
        try:
            stock = int(valor)
        except (TypeError, ValueError):
            raise ValueError("El stock debe ser un numero entero.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        self._stock = stock

    def vender(self, cantidad: int) -> bool:
        """Disminuye el stock solo si la cantidad solicitada es valida."""
        if cantidad <= 0:
            return False
        if self._stock < cantidad:
            return False
        self._stock -= cantidad
        return True

    def convertir_a_diccionario(self) -> dict:
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock,
        }

    def __str__(self) -> str:
        return f"[{self.codigo}] {self.nombre} - ${self.precio:.2f} - Stock: {self.stock}"