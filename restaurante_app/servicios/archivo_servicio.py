"""Servicio encargado de leer y escribir productos, usuarios y ventas en JSON."""
from __future__ import annotations

import json
from pathlib import Path

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class ArchivoServicio:
    def __init__(self, carpeta_datos: str = "datos") -> None:
        self._carpeta = Path(carpeta_datos)
        self._ruta_productos = self._carpeta / "productos.json"
        self._ruta_usuarios = self._carpeta / "usuarios.json"
        self._ruta_ventas = self._carpeta / "ventas.json"

    # ---------- Lectura y escritura genericas ----------
    def _leer_lista(self, ruta: Path, nombre: str) -> list:
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            print(f"El archivo de {nombre} no tiene un formato JSON valido.")
            return []
        except PermissionError:
            print(f"No hay permisos suficientes para leer el archivo de {nombre}.")
            return []

    def _guardar_lista(self, ruta: Path, datos: list, nombre: str) -> bool:
        try:
            ruta.parent.mkdir(parents=True, exist_ok=True)
            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
            return True
        except PermissionError:
            print(f"No hay permisos suficientes para guardar el archivo de {nombre}.")
            return False

    # ---------- Productos ----------
    def cargar_productos(self) -> list[Producto]:
        productos: list[Producto] = []
        for item in self._leer_lista(self._ruta_productos, "productos"):
            try:
                productos.append(
                    Producto(item["codigo"], item["nombre"], item["precio"], item.get("stock", 0))
                )
            except KeyError:
                print("Se encontro un producto incompleto y fue omitido.")
            except ValueError as error:
                print(f"Se encontro un producto con datos invalidos: {error}")
        return productos

    def guardar_productos(self, productos: list[Producto]) -> bool:
        datos = [producto.convertir_a_diccionario() for producto in productos]
        return self._guardar_lista(self._ruta_productos, datos, "productos")

    # ---------- Usuarios ----------
    def cargar_usuarios(self) -> list[Usuario]:
        usuarios: list[Usuario] = []
        for item in self._leer_lista(self._ruta_usuarios, "usuarios"):
            try:
                usuarios.append(Usuario(item["identificacion"], item["nombre"]))
            except KeyError:
                print("Se encontro un usuario incompleto y fue omitido.")
            except ValueError as error:
                print(f"Se encontro un usuario con datos invalidos: {error}")
        return usuarios

    def guardar_usuarios(self, usuarios: list[Usuario]) -> bool:
        datos = [usuario.convertir_a_diccionario() for usuario in usuarios]
        return self._guardar_lista(self._ruta_usuarios, datos, "usuarios")

    # ---------- Ventas ----------
    def cargar_ventas(self) -> list[Venta]:
        ventas: list[Venta] = []
        for item in self._leer_lista(self._ruta_ventas, "ventas"):
            try:
                ventas.append(Venta(item["usuario_id"], item["producto_codigo"], item["cantidad"]))
            except KeyError:
                print("Se encontro una venta incompleta y fue omitida.")
            except ValueError as error:
                print(f"Se encontro una venta con datos invalidos: {error}")
        return ventas

    def guardar_ventas(self, ventas: list[Venta]) -> bool:
        datos = [venta.convertir_a_diccionario() for venta in ventas]
        return self._guardar_lista(self._ruta_ventas, datos, "ventas")