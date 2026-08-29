# Restaurante App — Semana 11

**Estudiante:** Juan David Rivadeneira Cuascota
**Semestre:** Segundo semestre
**Asignatura:** Programación Orientada a Objetos

## Descripción del sistema

Aplicación de consola desarrollada en Python que administra productos, usuarios y ventas
de un restaurante. El sistema evoluciona el proyecto de la Semana 10 incorporando una
nueva operación de venta que relaciona a un Usuario con un Producto, controla el stock
disponible, registra la operación en una colección de objetos y conserva toda la
información mediante archivos JSON.

## Estructura del proyecto

restaurante_app/
├── datos/
│ ├── productos.json
│ ├── usuarios.json
│ └── ventas.json
├── modelos/
│ ├── init.py
│ ├── producto.py
│ ├── usuario.py
│ └── venta.py
├── servicios/
│ ├── init.py
│ ├── archivo_servicio.py
│ └── restaurante.py
└── main.py


## Responsabilidad de cada componente

- **modelos/producto.py**: clase `Producto`, con código, nombre, precio y stock. Valida
  que el stock nunca sea negativo y expone el método `vender()` para descontar cantidad.
- **modelos/usuario.py**: clase `Usuario`, con identificación y nombre. Valida que los
  datos no estén vacíos.
- **modelos/venta.py**: clase `Venta`, que representa la relación entre un `usuario_id`,
  un `producto_codigo` y una `cantidad`. No es un diccionario, es un objeto propio.
- **servicios/restaurante.py**: administra las colecciones de productos, usuarios y
  ventas; contiene las reglas de negocio (`buscar_producto`, `buscar_usuario`,
  `vender_producto`, `consultar_ventas_usuario`, etc.).
- **servicios/archivo_servicio.py**: centraliza la lectura y escritura de
  `productos.json`, `usuarios.json` y `ventas.json`, con manejo específico de
  excepciones.
- **main.py**: menú de consola que solicita datos con `input()` y llama a los métodos del
  servicio `Restaurante`, sin modificar directamente las colecciones internas.

## Funcionamiento del stock

Cada `Producto` mantiene un atributo `stock`. El setter de `stock` impide que se asigne un
valor negativo, y el método `vender(cantidad)` solo descuenta si `cantidad > 0` y hay
existencia suficiente. Si la venta no es válida, el stock permanece intacto.

## Relación Usuario–Producto mediante Venta

La operación `vender_producto(codigo_producto, identificacion_usuario, cantidad)` sigue
este flujo:

1. Busca al usuario y al producto en sus respectivas colecciones.
2. Verifica que ambos existan.
3. Valida que la cantidad sea mayor que cero y que el stock sea suficiente.
4. Crea un objeto `Venta` con `usuario_id`, `producto_codigo` y `cantidad`.
5. Agrega la venta a la colección `_ventas` mediante `append()`.
6. Descuenta el stock del producto llamando a `producto.vender(cantidad)`.

Si cualquiera de las validaciones falla, la operación retorna `False` y no se modifica
ninguna colección.

## Persistencia JSON

Las tres colecciones principales se guardan y recuperan en archivos JSON independientes:

- `productos.json`: conserva los productos y su stock actualizado.
- `usuarios.json`: conserva los usuarios registrados.
- `ventas.json`: conserva la relación usuario-producto-cantidad de cada venta.

Cada modelo implementa `convertir_a_diccionario()` para transformarse en un diccionario
compatible con `json.dump()`. Al iniciar el programa, `ArchivoServicio` lee cada archivo
con `json.load()` y reconstruye los objetos correspondientes. Después de cada operación
que modifica el sistema (registrar producto, registrar usuario, vender), se guardan los
archivos JSON afectados. Una venta modifica dos colecciones a la vez, por lo que se
guardan tanto `ventas.json` como `productos.json`.

## Excepciones controladas

- **FileNotFoundError**: si un archivo JSON todavía no existe, la aplicación inicia esa
  colección vacía en lugar de fallar.
- **json.JSONDecodeError**: si el archivo existe pero su contenido no es JSON válido, se
  informa el error y se continúa con una colección vacía.
- **PermissionError**: se controla al leer o guardar, informando que no hay permisos
  suficientes sin detener la aplicación.
- **KeyError**: al reconstruir objetos desde JSON, si falta una clave esperada, ese
  registro se omite y se informa, sin perder el resto de la colección.
- **ValueError**: usado en las validaciones propias de `Producto`, `Usuario` y `Venta`
  (por ejemplo, precio negativo, stock negativo, cantidad menor o igual a cero).

No se utiliza `except: pass` en ningún punto del proyecto.

## Ejecución

Desde la carpeta `restaurante_app`, ejecutar:

py main.py


La aplicación carga automáticamente los archivos de `datos/` al iniciar y guarda los
cambios después de cada operación que modifica el sistema.

## Pruebas realizadas

- Se registró un usuario (`U001 - Ana`) y un producto (`P001 - Hamburguesa`, stock 10).
- Se realizó una venta válida de 2 unidades: el stock del producto disminuyó
  correctamente a 8 y la venta quedó registrada en `ventas.json`.
- Se consultaron las ventas del usuario `U001`, mostrando correctamente el producto y la
  cantidad comprada.
- Se cerró el programa y se volvió a ejecutar `python main.py`: los productos, usuarios y
  ventas se recuperaron correctamente desde los archivos JSON.
- Se intentó vender una cantidad mayor a la disponible en stock: la operación fue
  rechazada y ni el stock ni la colección de ventas se vieron alterados.