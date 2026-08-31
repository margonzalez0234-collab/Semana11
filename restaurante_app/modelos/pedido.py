class Pedido:

    def __init__(
        self,
        usuario_id: str,
        producto: str,
        cantidad: int
    ) -> None:
        self.usuario_id = usuario_id
        self.producto = producto
        self.cantidad = cantidad
        self.activo = True

    @property
    def usuario_id(self) -> str:
        return self._usuario_id

    @usuario_id.setter
    def usuario_id(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El usuario no puede estar vacío")
        self._usuario_id = valor.strip()

    @property
    def producto(self) -> str:
        return self._producto

    @producto.setter
    def producto(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El producto no puede estar vacío")
        self._producto = valor.strip()

    @property
    def cantidad(self) -> int:
        return self._cantidad

    @cantidad.setter
    def cantidad(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        self._cantidad = valor

    @property
    def activo(self) -> bool:
        return self._activo

    @activo.setter
    def activo(self, valor: bool) -> None:
        self._activo = valor

    def cancelar(self) -> bool:
        if not self._activo:
            return False
        self._activo = False
        return True

    def activar(self) -> bool:
        if self._activo:
            return False
        self._activo = True
        return True

    def convertir_a_diccionario(self) -> dict:
        return {
            "usuario_id": self.usuario_id,
            "producto": self.producto,
            "cantidad": self.cantidad,
            "activo": self.activo
        }

    def __str__(self) -> str:
        return (
            f"Usuario: {self.usuario_id} | "
            f"Producto: {self.producto} | "
            f"Cantidad: {self.cantidad} | "
            f"Activo: {self.activo}"
        )