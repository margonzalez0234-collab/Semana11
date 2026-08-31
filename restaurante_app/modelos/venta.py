class Venta:

    def __init__(self, usuario_id: str, producto: str, cantidad: int =1) -> None:
        self.usuario_id = usuario_id
        self.producto = producto
        self.cantidad = cantidad

        @property
        def usuario_id(self)-> str:
            return self._usuario_id

        @usuario_id.setter
        def usuario_id(self, valor:str)-> None:
            if not valor or not valor.strip():
                raise ValueError("La identificaion del usuario no puede estar vacia.")
            self._usuario_id = valor.strip()

        @property
        def producto(sef) -> str:
            return self._producto

        @producto.setter
        def prodcuto(self, valor: str) -> None:
            if not valor or not valor.strip():
                raise ValueError("El nombre del producto no puede estar vacio.")
            self._producto = valor.strip()

        @property
        def cantidad(self) -> int:
            return self._cantidad

        @cantidad.setter
        def cantidad(self, valor: int) -> None:
            try:
                cantidad = int (valor)
            except (TypeError, ValueError):
                raise ValueError("La cantidad debe ser un numero entero.")
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser mayor que cero.")
            self._cantidad = cantidad

    def convertir_a_dicciionario(self) -> dict:
        return {
            "usuario_id": self.usuario_id,
            "producto": self.producto,
            "cantidad": self.cantidad,
        }

    def __str__(self) -> str:
        return (
            f"Usuario: {self.usuario_id} | {self.producto} |"
            f"Cantidad: { self.cantidad}"
        )