# Restaurante App - Semana 11

## Descripción

Restaurante App es una aplicación de consola desarrollada en Python
utilizando Programación Orientada a Objetos (POO).

El proyecto permite administrar productos y usuarios, realizar
pedidos y registrar ventas. La información se almacena mediante
archivos JSON para conservar los datos del sistema.

En la Semana 11 se incorpora principalmente la gestión de ventas,
relacionando un usuario con un producto, validando el stock disponible
y registrando la operación realizada.

---

## Objetivo

El objetivo del proyecto es desarrollar un sistema de gestión para
un restaurante utilizando clases, objetos, colecciones y
persistencia de información mediante archivos JSON.

La aplicación permite administrar:

- Productos.
- Usuarios.
- Pedidos.
- Ventas.

La operación principal incorporada en la Semana 11 es:

```text
Usuario + Producto → Venta

Cuando un usuario realiza una venta, el sistema comprueba que el
usuario y el producto existan, valida la cantidad solicitada y
comprueba que exista stock suficiente.

Si la operación es válida, se registra una nueva Venta y se
disminuye el stock del producto.

Estructura del proyecto
restaurante_app/
│
├── datos/
│   ├── productos.json
│   ├── usuario.json
│   ├── pedidos.json
│   └── ventas.json
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   ├── pedido.py
│   └── venta.py
│
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante_servicio.py
│
├── main.py
└── README.md
Carpeta datos

La carpeta datos contiene los archivos JSON utilizados para
almacenar la información del sistema.

productos.json

Almacena los productos registrados en el restaurante.

Cada producto contiene información como:

nombre: nombre del producto.
precio: precio del producto.
descripcion: descripción del producto.
tipo: tipo de operación asociada al producto.
disponible: indica si está disponible.
stock: cantidad disponible.

El stock se actualiza después de realizar una venta.

usuario.json

Almacena los usuarios registrados en el sistema.

Cada usuario contiene:

identificacion: identificador del usuario.
nombre: nombre del usuario.

La identificación permite relacionar al usuario con sus pedidos y
ventas.

pedidos.json

Almacena los pedidos realizados por los usuarios.

Cada pedido relaciona un usuario con un producto y contiene:

usuario_id: identificación del usuario.
producto: producto solicitado.
cantidad: cantidad solicitada.
activo: indica si el pedido continúa activo.

La estructura de pedidos permite conservar esta relación:

Usuario → Pedido → Producto
ventas.json

Almacena las ventas realizadas en el restaurante.

Cada venta relaciona un usuario con un producto y registra:

usuario_id: identificación del usuario.
producto: producto vendido.
cantidad: cantidad vendida.

La estructura permite representar:

Usuario → Venta → Producto
Carpeta modelos

La carpeta modelos contiene las clases principales del sistema.

producto.py

Contiene la clase Producto.

Representa los productos del restaurante y administra información
como el nombre, precio, descripción, tipo, disponibilidad y stock.

El método relacionado con la venta permite disminuir el stock sin
permitir que llegue a valores negativos.

usuario.py

Contiene la clase Usuario.

Representa a las personas registradas en el sistema.

Sus principales atributos son:

Identificación.
Nombre.
pedido.py

Contiene la clase Pedido.

Representa un pedido realizado por un usuario.

Sus principales datos son:

Usuario.
Producto.
Cantidad.
Estado activo.

Permite conservar los pedidos realizados y su estado.

venta.py

Contiene la clase Venta.

Representa una venta realizada en el restaurante.

Una venta contiene como mínimo:

usuario_id
producto_codigo
cantidad

La clase permite conservar la relación entre el usuario y el
producto vendido.

Carpeta servicios

La carpeta servicios contiene las clases encargadas de administrar
las operaciones y la persistencia del sistema.

archivo_servicio.py

Contiene la clase ArchivoServicio.

Su función es leer y guardar la información de los archivos JSON.

Permite trabajar con:

productos.json
usuario.json
pedidos.json
ventas.json

El proceso de persistencia utiliza:

Objetos Python
      ↓
convertir_a_diccionario()
      ↓
Diccionarios
      ↓
json.dump()
      ↓
Archivo JSON

Para recuperar los datos:

Archivo JSON
      ↓
json.load()
      ↓
Diccionarios
      ↓
Objetos Python

También controla errores como:

FileNotFoundError
json.JSONDecodeError
PermissionError
KeyError
ValueError
restaurante_servicio.py

Contiene la clase RestauranteServicio.

Esta clase administra las colecciones de:

Productos.
Usuarios.
Pedidos.
Ventas.

También contiene las reglas de negocio del sistema.

Entre sus operaciones se encuentran:

Registrar productos.
Buscar productos.
Actualizar productos.
Eliminar productos.
Registrar usuarios.
Buscar usuarios.
Actualizar usuarios.
Eliminar usuarios.
Realizar pedidos.
Cancelar pedidos.
Registrar ventas.
Consultar operaciones de un usuario.
Operación de venta

La operación principal de la Semana 11 es:

vender_producto(codigo_producto, identificacion_usuario, cantidad)

Antes de realizar una venta se comprueba:

Que el usuario exista.
Que el producto exista.
Que la cantidad sea mayor que cero.
Que exista stock suficiente.

Cuando todas las condiciones son correctas:

Usuario
   ↓
Producto
   ↓
Validar cantidad
   ↓
Validar stock
   ↓
Crear Venta
   ↓
Agregar Venta a la colección
   ↓
Disminuir stock
   ↓
Guardar ventas.json
   ↓
Guardar productos.json
Control de stock

Cada producto posee un atributo stock que representa la cantidad
disponible.

Ejemplo:

Stock inicial:       10
Cantidad vendida:     2
Stock final:          8

El sistema rechaza una venta cuando la cantidad solicitada es mayor
que el stock disponible.

El stock nunca debe quedar en un valor negativo.

Consulta de ventas por usuario

El sistema permite consultar las ventas realizadas por un usuario.

Para realizar esta consulta se recorre la colección de objetos
Venta y se filtran las ventas que pertenecen a la identificación
consultada.

Ejemplo:

Usuario: U001

Ventas:
- Producto 1 | Cantidad: 2
- Producto 2 | Cantidad: 1

Esta operación demuestra el uso de colecciones para recorrer,
comparar y filtrar objetos.

Persistencia

La aplicación conserva la información mediante archivos JSON.

Los principales datos almacenados son:

productos.json
usuario.json
pedidos.json
ventas.json

Al iniciar el programa, los archivos son leídos y sus registros son
convertidos nuevamente en objetos Python.

Después de modificar información, los cambios son guardados en los
archivos correspondientes.

En una venta correcta se actualizan:

ventas.json
productos.json

Esto permite conservar tanto la venta realizada como el nuevo stock
del producto.

Main.py

El archivo main.py es el punto de entrada de la aplicación.

Se encarga de:

Mostrar el menú.
Solicitar información mediante input().
Llamar a los métodos de RestauranteServicio.
Mostrar los resultados al usuario.
Solicitar datos para productos, usuarios, pedidos y ventas.

El main.py no administra directamente las colecciones internas,
sino que utiliza RestauranteServicio.

Menú principal

El programa cuenta con las siguientes opciones:

===== RESTAURANTE APP =====

GESTION DE PRODUCTOS
1. Registrar producto
2. Buscar producto
3. Actualizar producto
4. Eliminar producto
5. Listar productos

GESTION DE USUARIOS
6. Registrar usuario
7. Buscar usuario
8. Actualizar usuario
9. Eliminar usuario
10. Listar usuarios

OPERACIONES
11. Realizar pedido
12. Cancelar pedido
13. Vender producto
14. Consultar operaciones de usuario

0. Salir
