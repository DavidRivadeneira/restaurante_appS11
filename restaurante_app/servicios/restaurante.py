"""Servicio principal: administra las colecciones y las reglas de negocio."""
from __future__ import annotations

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class Restaurante:
    def __init__(
        self,
        productos: list[Producto] | None = None,
        usuarios: list[Usuario] | None = None,
        ventas: list[Venta] | None = None,
    ) -> None:
        self._productos: list[Producto] = productos or []
        self._usuarios: list[Usuario] = usuarios or []
        self._ventas: list[Venta] = ventas or []

    # ---------- Busquedas ----------
    def buscar_producto(self, codigo: str) -> Producto | None:
        codigo = codigo.strip()
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        identificacion = identificacion.strip()
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None

    # ---------- Productos ----------
    def registrar_producto(self, codigo: str, nombre: str, precio: float, stock: int) -> bool:
        if self.buscar_producto(codigo) is not None:
            return False
        try:
            producto = Producto(codigo, nombre, precio, stock)
        except ValueError as error:
            print(f"No se pudo registrar el producto: {error}")
            return False
        self._productos.append(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return list(self._productos)

    # ---------- Usuarios ----------
    def registrar_usuario(self, identificacion: str, nombre: str) -> bool:
        if self.buscar_usuario(identificacion) is not None:
            return False
        try:
            usuario = Usuario(identificacion, nombre)
        except ValueError as error:
            print(f"No se pudo registrar el usuario: {error}")
            return False
        self._usuarios.append(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return list(self._usuarios)

    # ---------- Operacion principal: vender_producto ----------
    def vender_producto(self, codigo_producto: str, identificacion_usuario: str, cantidad: int) -> bool:
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None or producto is None:
            return False

        if cantidad <= 0 or producto.stock < cantidad:
            return False

        try:
            venta = Venta(usuario.identificacion, producto.codigo, cantidad)
        except ValueError as error:
            print(f"No se pudo registrar la venta: {error}")
            return False

        self._ventas.append(venta)
        producto.vender(cantidad)
        return True

    # ---------- Consulta: recorrido y filtrado ----------
    def consultar_ventas_usuario(self, identificacion_usuario: str) -> list[Venta]:
        identificacion_usuario = identificacion_usuario.strip()
        ventas_usuario: list[Venta] = []
        for venta in self._ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)
        return ventas_usuario

    def listar_ventas(self) -> list[Venta]:
        return list(self._ventas)