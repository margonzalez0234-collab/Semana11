from modelos.producto import Producto
from modelos.pedido import Pedido
from modelos.usuario import Usuario
from modelos.venta import Venta


class RestauranteServicio:

    def __init__(
        self,
        productos_iniciales: list[Producto] | None = None,
        usuarios_iniciales: list[Usuario] | None = None,
        pedidos_iniciales: list[Pedido] | None = None,
        ventas_iniciales: list[Venta] | None = None,
    ) -> None:

        self._productos: list[Producto] = (
            productos_iniciales.copy() if productos_iniciales else []
        )

        self._usuarios: list[Usuario] = (
            usuarios_iniciales.copy() if usuarios_iniciales else []
        )

        self._pedidos: list[Pedido] = (
            pedidos_iniciales.copy() if pedidos_iniciales else []
        )

        self._ventas: list[Venta] = (
            ventas_iniciales.copy() if ventas_iniciales else []
        )

        self.sincronizar_estado_pedidos()

    def sincronizar_estado_pedidos(self) -> None:
        # Primero todos los productos de pedido quedan disponibles.
        for producto in self._productos:
            if producto.tipo == Producto.TIPO_PEDIDO:
                producto.disponible = True

        # Luego los pedidos activos vuelven a marcar el producto
        # como no disponible.
        for pedido in self._pedidos:
            if pedido.activo:
                producto = self.buscar_producto(pedido.producto)

                if producto is not None:
                    producto.disponible = False

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.nombre) is not None:
            return False

        self._productos.append(producto)
        return True

    def buscar_producto(self, nombre: str) -> Producto | None:
        nombre = nombre.strip()

        for producto in self._productos:
            if producto.nombre == nombre:
                return producto

        return None

    def actualizar_producto(
        self,
        nombre: str,
        nuevo_precio: float,
        nueva_descripcion: str,
        nuevo_tipo: str,
        nuevo_stock: int,
    ) -> bool:

        producto = self.buscar_producto(nombre)

        if producto is None:
            return False

        producto.precio = nuevo_precio
        producto.descripcion = nueva_descripcion
        producto.tipo = nuevo_tipo
        producto.stock = nuevo_stock

        if producto.es_de_venta():
            producto.disponible = False

        return True

    def eliminar_producto(self, nombre: str) -> bool:
        producto = self.buscar_producto(nombre)

        if producto is None:
            return False

        if self.buscar_pedido_activo(nombre) is not None:
            return False

        self._productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self._productos.copy()

    def contar_productos(self) -> int:
        return len(self._productos)

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False

        self._usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        identificacion = identificacion.strip()

        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario

        return None

    def actualizar_usuario(
        self,
        identificacion: str,
        nuevo_nombre: str,
    ) -> bool:

        usuario = self.buscar_usuario(identificacion)

        if usuario is None:
            return False

        usuario.nombre = nuevo_nombre
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)

        if usuario is None:
            return False

        if self.usuario_tiene_pedidos_activos(identificacion):
            return False

        self._usuarios.remove(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return self._usuarios.copy()

    def hacer_pedido(
        self,
        nombre_producto: str,
        identificacion_usuario: str,
        cantidad: int = 1,
    ) -> bool:

        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(nombre_producto)

        if usuario is None or producto is None:
            return False

        if not producto.es_de_pedido():
            return False

        if not producto.disponible:
            return False

        if cantidad <= 0:
            return False

        if producto.stock < cantidad:
            return False

        pedido = Pedido(
            usuario.identificacion,
            producto.nombre,
            cantidad,
        )

        self._pedidos.append(pedido)

        producto.stock -= cantidad

        if producto.stock == 0:
            producto.disponible = False

        return True

    def cancelar_pedido(
        self,
        nombre_producto: str,
        identificacion_usuario: str,
    ) -> bool:

        pedido = self.buscar_pedido_activo(nombre_producto)
        producto = self.buscar_producto(nombre_producto)

        if pedido is None or producto is None:
            return False

        if pedido.usuario_id != identificacion_usuario.strip():
            return False

        pedido.finalizar()

        producto.stock += pedido.cantidad
        producto.disponible = True

        return True

    def vender_producto(
        self,
        nombre_producto: str,
        identificacion_usuario: str,
        cantidad: int = 1,
    ) -> bool:

        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(nombre_producto)

        if usuario is None or producto is None:
            return False

        if not producto.es_de_venta():
            return False

        if cantidad <= 0:
            return False

        if producto.stock < cantidad:
            return False

        venta = Venta(
            usuario.identificacion,
            producto.nombre,
            cantidad,
        )

        self._ventas.append(venta)

        producto.vender(cantidad)

        return True

    def buscar_pedido_activo(
        self,
        nombre_producto: str,
    ) -> Pedido | None:

        nombre_producto = nombre_producto.strip()

        for pedido in self._pedidos:
            if (
                pedido.producto == nombre_producto
                and pedido.activo
            ):
                return pedido

        return None

    def usuario_tiene_pedidos_activos(
        self,
        identificacion: str,
    ) -> bool:

        identificacion = identificacion.strip()

        for pedido in self._pedidos:
            if (
                pedido.usuario_id == identificacion
                and pedido.activo
            ):
                return True

        return False

    def obtener_identificacion_pedido(
        self,
        nombre_producto: str,
    ) -> str | None:

        pedido = self.buscar_pedido_activo(nombre_producto)

        if pedido is None:
            return None

        return pedido.usuario_id

    def listar_pedidos(self) -> list[Pedido]:
        return self._pedidos.copy()

    def listar_ventas(self) -> list[Venta]:
        return self._ventas.copy()

    def consultar_operaciones_usuario(
        self,
        identificacion_usuario: str,
    ) -> tuple[list[Pedido], list[Venta]]:

        identificacion_usuario = identificacion_usuario.strip()

        pedidos_usuario: list[Pedido] = []
        ventas_usuario: list[Venta] = []

        for pedido in self._pedidos:
            if (
                pedido.usuario_id == identificacion_usuario
                and pedido.activo
            ):
                pedidos_usuario.append(pedido)

        for venta in self._ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)

        return pedidos_usuario, ventas_usuario


