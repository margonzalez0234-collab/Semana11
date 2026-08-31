from pathlib import Path

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante_servicio import RestauranteServicio


OPCIONES_MENU = (
    ("1", "Registrar producto"),
    ("2", "Buscar producto"),
    ("3", "Actualizar producto"),
    ("4", "Eliminar producto"),
    ("5", "Listar productos"),
    ("6", "Registrar usuario"),
    ("7", "Buscar usuario"),
    ("8", "Actualizar usuario"),
    ("9", "Eliminar usuario"),
    ("10", "Listar usuarios"),
    ("11", "Realizar pedido"),
    ("12", "Cancelar pedido"),
    ("13", "Vender producto"),
    ("14", "Consultar operaciones de usuario"),
    ("0", "Salir"),
)


def pedir_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def pedir_entero(
    mensaje: str,
    valor_por_defecto: int | None = None
) -> int:

    texto = pedir_texto(mensaje)

    if texto == "" and valor_por_defecto is not None:
        return valor_por_defecto

    return int(texto)


def pedir_float(mensaje: str) -> float:
    return float(pedir_texto(mensaje))


def mostrar_menu() -> None:
    print("\n===== RESTAURANTE APP =====")

    print("\nGESTION DE PRODUCTOS")
    for numero, descripcion in OPCIONES_MENU[:5]:
        print(f"{numero}. {descripcion}")

    print("\nGESTION DE USUARIOS")
    for numero, descripcion in OPCIONES_MENU[5:10]:
        print(f"{numero}. {descripcion}")

    print("\nOPERACIONES")
    for numero, descripcion in OPCIONES_MENU[10:14]:
        print(f"{numero}. {descripcion}")

    print("\n0. Salir")


def guardar_productos(
    archivo_servicio: ArchivoServicio,
    restaurante: RestauranteServicio,
) -> None:

    guardado = archivo_servicio.guardar_productos(
        restaurante.listar_productos()
    )

    if not guardado:
        print("Los cambios de productos no pudieron guardarse.")


def guardar_usuarios(
    archivo_servicio: ArchivoServicio,
    restaurante: RestauranteServicio,
) -> None:

    guardado = archivo_servicio.guardar_usuarios(
        restaurante.listar_usuarios()
    )

    if not guardado:
        print("Los cambios de usuarios no pudieron guardarse.")


def guardar_pedidos(
    archivo_servicio: ArchivoServicio,
    restaurante: RestauranteServicio,
) -> None:

    guardado = archivo_servicio.guardar_pedidos(
        restaurante.listar_pedidos()
    )

    if not guardado:
        print("Los cambios de pedidos no pudieron guardarse.")


def guardar_ventas(
    archivo_servicio: ArchivoServicio,
    restaurante: RestauranteServicio,
) -> None:

    guardado = archivo_servicio.guardar_ventas(
        restaurante.listar_ventas()
    )

    if not guardado:
        print("Los cambios de ventas no pudieron guardarse.")


# ---------------------------------------------------------
# PRODUCTOS
# ---------------------------------------------------------

def registrar_producto(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Registrar producto ---")

    nombre = pedir_texto("Nombre: ")
    precio = pedir_float("Precio: ")
    descripcion = pedir_texto("Descripcion: ")
    tipo = pedir_texto("Tipo (PEDIDO/VENTA): ")

    try:
        stock = pedir_entero("Stock: ")

        producto = Producto(
            nombre,
            precio,
            descripcion,
            True,
            stock,
        )

        producto.tipo = tipo

        registrado = restaurante.registrar_producto(producto)

        if registrado:
            print("Producto registrado correctamente.")
            guardar_productos(archivo_servicio, restaurante)
        else:
            print("El producto ya se encuentra registrado.")

    except ValueError as error:
        print(error)


def buscar_producto(
    restaurante: RestauranteServicio,
) -> None:

    print("\n--- Buscar producto ---")

    nombre = pedir_texto("Nombre del producto: ")

    producto = restaurante.buscar_producto(nombre)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print(producto)


def actualizar_producto(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Actualizar producto ---")

    nombre = pedir_texto("Nombre del producto: ")

    producto = restaurante.buscar_producto(nombre)

    if producto is None:
        print("Producto no encontrado.")
        return

    try:
        nuevo_precio = pedir_float("Nuevo precio: ")
        nueva_descripcion = pedir_texto("Nueva descripcion: ")
        nuevo_tipo = pedir_texto("Nuevo tipo (PEDIDO/VENTA): ")
        nuevo_stock = pedir_entero("Nuevo stock: ")

        actualizado = restaurante.actualizar_producto(
            nombre,
            nuevo_precio,
            nueva_descripcion,
            nuevo_tipo,
            nuevo_stock,
        )

        if actualizado:
            print("Producto actualizado correctamente.")
            guardar_productos(archivo_servicio, restaurante)
        else:
            print("No se pudo actualizar el producto.")

    except ValueError as error:
        print(error)


def eliminar_producto(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Eliminar producto ---")

    nombre = pedir_texto("Nombre del producto: ")

    eliminado = restaurante.eliminar_producto(nombre)

    if eliminado:
        print("Producto eliminado correctamente.")
        guardar_productos(archivo_servicio, restaurante)
    else:
        print("No se pudo eliminar el producto.")


def listar_productos(
    restaurante: RestauranteServicio,
) -> None:

    print("\n--- Lista de productos ---")

    productos = restaurante.listar_productos()

    if len(productos) == 0:
        print("No hay productos registrados.")
        return

    for indice, producto in enumerate(productos):
        print(f"{indice + 1}. {producto}")

    print(f"\nTotal de productos: {restaurante.contar_productos()}")


# ---------------------------------------------------------
# USUARIOS
# ---------------------------------------------------------

def registrar_usuario(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Registrar usuario ---")

    identificacion = pedir_texto("Identificacion: ")
    nombre = pedir_texto("Nombre: ")

    try:
        usuario = Usuario(
            identificacion,
            nombre
        )

        registrado = restaurante.registrar_usuario(usuario)

        if registrado:
            print("Usuario registrado correctamente.")
            guardar_usuarios(archivo_servicio, restaurante)
        else:
            print("La identificacion ya se encuentra registrada.")

    except ValueError as error:
        print(error)


def buscar_usuario(
    restaurante: RestauranteServicio,
) -> None:

    print("\n--- Buscar usuario ---")

    identificacion = pedir_texto(
        "Identificacion del usuario: "
    )

    usuario = restaurante.buscar_usuario(
        identificacion
    )

    if usuario is None:
        print("Usuario no encontrado.")
    else:
        print(usuario)


def actualizar_usuario(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Actualizar usuario ---")

    identificacion = pedir_texto(
        "Identificacion del usuario: "
    )

    if restaurante.buscar_usuario(identificacion) is None:
        print("Usuario no encontrado.")
        return

    nuevo_nombre = pedir_texto("Nuevo nombre: ")

    try:
        actualizado = restaurante.actualizar_usuario(
            identificacion,
            nuevo_nombre
        )

        if actualizado:
            print("Usuario actualizado correctamente.")
            guardar_usuarios(archivo_servicio, restaurante)
        else:
            print("No se pudo actualizar el usuario.")

    except ValueError as error:
        print(error)


def eliminar_usuario(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Eliminar usuario ---")

    identificacion = pedir_texto(
        "Identificacion del usuario: "
    )

    eliminado = restaurante.eliminar_usuario(
        identificacion
    )

    if eliminado:
        print("Usuario eliminado correctamente.")
        guardar_usuarios(archivo_servicio, restaurante)
    else:
        print(
            "No se pudo eliminar el usuario "
            "o tiene pedidos activos."
        )


def listar_usuarios(
    restaurante: RestauranteServicio,
) -> None:

    print("\n--- Lista de usuarios ---")

    usuarios = restaurante.listar_usuarios()

    if len(usuarios) == 0:
        print("No hay usuarios registrados.")
        return

    for indice, usuario in enumerate(usuarios):
        print(f"{indice + 1}. {usuario}")


# ---------------------------------------------------------
# PEDIDOS
# ---------------------------------------------------------

def realizar_pedido(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Realizar pedido ---")

    nombre_producto = pedir_texto(
        "Nombre del producto: "
    )

    identificacion_usuario = pedir_texto(
        "Identificacion del usuario: "
    )

    try:
        cantidad = pedir_entero(
            "Cantidad (Enter para 1): ",
            1
        )

        realizado = restaurante.hacer_pedido(
            nombre_producto,
            identificacion_usuario,
            cantidad
        )

        if realizado:
            print("Pedido realizado correctamente.")

            guardar_pedidos(
                archivo_servicio,
                restaurante
            )

            guardar_productos(
                archivo_servicio,
                restaurante
            )

        else:
            print("No fue posible realizar el pedido.")

    except ValueError as error:
        print(error)


def cancelar_pedido(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Cancelar pedido ---")

    nombre_producto = pedir_texto(
        "Nombre del producto: "
    )

    identificacion_usuario = pedir_texto(
        "Identificacion del usuario: "
    )

    cancelado = restaurante.cancelar_pedido(
        nombre_producto,
        identificacion_usuario
    )

    if cancelado:
        print("Pedido cancelado correctamente.")

        guardar_pedidos(
            archivo_servicio,
            restaurante
        )

        guardar_productos(
            archivo_servicio,
            restaurante
        )

    else:
        print(
            "No se pudo cancelar el pedido."
        )


# ---------------------------------------------------------
# VENTAS
# ---------------------------------------------------------

def vender_producto(
    restaurante: RestauranteServicio,
    archivo_servicio: ArchivoServicio,
) -> None:

    print("\n--- Vender producto ---")

    nombre_producto = pedir_texto(
        "Nombre del producto: "
    )

    identificacion_usuario = pedir_texto(
        "Identificacion del usuario: "
    )

    try:
        cantidad = pedir_entero(
            "Cantidad (Enter para 1): ",
            1
        )

        vendido = restaurante.vender_producto(
            nombre_producto,
            identificacion_usuario,
            cantidad
        )

        if vendido:
            print("Venta registrada correctamente.")

            guardar_ventas(
                archivo_servicio,
                restaurante
            )

            guardar_productos(
                archivo_servicio,
                restaurante
            )

        else:
            print("No fue posible realizar la venta.")

    except ValueError as error:
        print(error)


# ---------------------------------------------------------
# CONSULTAS
# ---------------------------------------------------------

def consultar_operaciones_usuario(
    restaurante: RestauranteServicio,
) -> None:

    print("\n--- Operaciones de usuario ---")

    identificacion = pedir_texto(
        "Identificacion del usuario: "
    )

    usuario = restaurante.buscar_usuario(
        identificacion
    )

    if usuario is None:
        print("Usuario no encontrado.")
        return

    pedidos, ventas = (
        restaurante.consultar_operaciones_usuario(
            identificacion
        )
    )

    print(f"\nUsuario: {usuario.nombre}")

    print("\nPedidos:")

    if len(pedidos) == 0:
        print("- Sin pedidos activos")
    else:
        for pedido in pedidos:
            print(
                f"- {pedido.producto} | "
                f"Cantidad: {pedido.cantidad}"
            )

    print("\nVentas:")

    if len(ventas) == 0:
        print("- Sin ventas registradas")
    else:
        for venta in ventas:
            print(
                f"- {venta.producto} | "
                f"Cantidad: {venta.cantidad}"
            )


# ---------------------------------------------------------
# MENU PRINCIPAL
# ---------------------------------------------------------

def ejecutar_menu() -> None:

    ruta_datos = (
        Path(__file__).resolve().parent / "datos"
    )

    archivo_servicio = ArchivoServicio(
        str(ruta_datos)
    )

    restaurante = RestauranteServicio(
        archivo_servicio.cargar_productos(),
        archivo_servicio.cargar_usuarios(),
        archivo_servicio.cargar_pedidos(),
        archivo_servicio.cargar_ventas(),
    )

    guardar_productos(
        archivo_servicio,
        restaurante
    )

    opciones = {
        "1": lambda: registrar_producto(
            restaurante,
            archivo_servicio
        ),
        "2": lambda: buscar_producto(
            restaurante
        ),
        "3": lambda: actualizar_producto(
            restaurante,
            archivo_servicio
        ),
        "4": lambda: eliminar_producto(
            restaurante,
            archivo_servicio
        ),
        "5": lambda: listar_productos(
            restaurante
        ),
        "6": lambda: registrar_usuario(
            restaurante,
            archivo_servicio
        ),
        "7": lambda: buscar_usuario(
            restaurante
        ),
        "8": lambda: actualizar_usuario(
            restaurante,
            archivo_servicio
        ),
        "9": lambda: eliminar_usuario(
            restaurante,
            archivo_servicio
        ),
        "10": lambda: listar_usuarios(
            restaurante
        ),
        "11": lambda: realizar_pedido(
            restaurante,
            archivo_servicio
        ),
        "12": lambda: cancelar_pedido(
            restaurante,
            archivo_servicio
        ),
        "13": lambda: vender_producto(
            restaurante,
            archivo_servicio
        ),
        "14": lambda: consultar_operaciones_usuario(
            restaurante
        ),
    }

    while True:

        mostrar_menu()

        opcion = pedir_texto(
            "Seleccione una opcion: "
        )

        if opcion == "0":
            print("Gracias por usar Restaurante App.")
            break

        accion = opciones.get(opcion)

        if accion is None:
            print("Opcion invalida.")
        else:
            accion()


if __name__ == "__main__":
    ejecutar_menu()

            