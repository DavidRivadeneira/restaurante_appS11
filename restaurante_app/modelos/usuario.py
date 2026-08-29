"""Modelo Usuario: representa a la persona registrada que puede comprar."""
from __future__ import annotations


class Usuario:
    def __init__(self, identificacion: str, nombre: str) -> None:
        self.identificacion = identificacion
        self.nombre = nombre

    @property
    def identificacion(self) -> str:
        return self._identificacion

    @identificacion.setter
    def identificacion(self, valor: str) -> None:
        valor = str(valor).strip()
        if not valor:
            raise ValueError("La identificacion del usuario no puede estar vacia.")
        self._identificacion = valor

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        valor = str(valor).strip()
        if not valor:
            raise ValueError("El nombre del usuario no puede estar vacio.")
        self._nombre = valor

    def convertir_a_diccionario(self) -> dict:
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
        }

    def __str__(self) -> str:
        return f"{self.identificacion} - {self.nombre}"