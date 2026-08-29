"""Punto de entrada de la aplicacion restaurante_app - Semana 11."""
from __future__ import annotations

from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante


def pedir_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def pedir_entero(mensaje: str) -> int:
    while True:
        texto = pedir_texto(mensaje)
        try:
            return int(texto)
        except ValueError:
            print("Debe ingresar un numero entero valido.")


def pedir_decimal(mensaje: str) -> float:
    while True:
        texto = pedir_texto(mensaje)
        try:
            return float(texto)
        except ValueError:
            print("Debe ingresar un numero valido.")


def mostrar_menu() -> None:
    print("\n===== RESTAURANTE APP - Semana 11 =====")
    print("1. Registrar usuario")
    print("2. Listar usuarios")
    print("3. Registrar producto")
    print("4. Listar productos")
    print("5. Vender producto")
    print("6. Consultar ventas de un usuario")
    print("7. Listar todas las ventas")
    print("0. Salir")


def main() -> None:
    archivo_servicio = ArchivoServicio()
    restaurante = Restaurante(
        archivo_servicio.cargar_productos(),
        archivo_servicio.cargar_usuarios(),
        archivo_servicio.cargar_ventas(),
    )

    while True:
        mostrar_menu()
        opcion = pedir_texto("Seleccione una opcion: ")

        if opcion == "1":
            identificacion = pedir_texto("Identificacion: ")
            nombre = pedir_texto("Nombre: ")
            if restaurante.registrar_usuario(identificacion, nombre):
                archivo_servicio.guardar_usuarios(restaurante.listar_usuarios())
                print("Usuario registrado correctamente.")
            else:
                print("No se pudo registrar el usuario (ya existe o datos invalidos).")

        elif opcion == "2":
            usuarios = restaurante.listar_usuarios()
            if not usuarios:
                print("No hay usuarios registrados.")
            for usuario in usuarios:
                print(usuario)

        elif opcion == "3":
            codigo = pedir_texto("Codigo del producto: ")
            nombre = pedir_texto("Nombre del producto: ")
            precio = pedir_decimal("Precio: ")
            stock = pedir_entero("Stock inicial: ")
            if restaurante.registrar_producto(codigo, nombre, precio, stock):
                archivo_servicio.guardar_productos(restaurante.listar_productos())
                print("Producto registrado correctamente.")
            else:
                print("No se pudo registrar el producto (ya existe o datos invalidos).")

        elif opcion == "4":
            productos = restaurante.listar_productos()
            if not productos:
                print("No hay productos registrados.")
            for producto in productos:
                print(producto)

        elif opcion == "5":
            codigo = pedir_texto("Codigo del producto: ")
            identificacion = pedir_texto("Identificacion del usuario: ")
            cantidad = pedir_entero("Cantidad a vender: ")
            vendido = restaurante.vender_producto(codigo, identificacion, cantidad)
            if vendido:
                archivo_servicio.guardar_ventas(restaurante.listar_ventas())
                archivo_servicio.guardar_productos(restaurante.listar_productos())
                print("Venta registrada correctamente.")
            else:
                print("No se pudo registrar la venta (usuario/producto inexistente, cantidad invalida o stock insuficiente).")

        elif opcion == "6":
            identificacion = pedir_texto("Identificacion del usuario: ")
            ventas = restaurante.consultar_ventas_usuario(identificacion)
            if not ventas:
                print("Este usuario no tiene ventas registradas.")
            for venta in ventas:
                producto = restaurante.buscar_producto(venta.producto_codigo)
                nombre_producto = producto.nombre if producto else "Producto no encontrado"
                print(f"{nombre_producto} ({venta.producto_codigo}) - Cantidad: {venta.cantidad}")

        elif opcion == "7":
            ventas = restaurante.listar_ventas()
            if not ventas:
                print("No hay ventas registradas.")
            for venta in ventas:
                print(venta)

        elif opcion == "0":
            print("Hasta luego.")
            break

        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    main()