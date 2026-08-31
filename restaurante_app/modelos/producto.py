class Producto:

    TIPO_PEDIDO = "PEDIDO"
    TIPO_VENTA = "VENTA"
    TIPOS_VALIDOS = (TIPO_PEDIDO, TIPO_VENTA)
def __init__(
            self,
            nombre : str,
            precio : float,
            descripcion : str,
            disponible : bool = True,
            stock: int = 0,
       ) ->  None:
        self.nombre = nombre
        self.precio = precio
        self.descripcion = descripcion
        self.disponible = disponible
        self.stock = stock 

        if self.es_de_venta():
            self.disponible = False

@property
def nombre(self) -> str:
        return self._nombre

@nombre.setter
def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = valor.strip()
@property
def precio(self) -> float:
        return self._precio

@precio.setter
def precio(self, valor: float) -> None:
        if not valor or not valor.strip():
            raise ValueError("El precio del producto no puede estar vacío.")
        self._precio = float(valor.strip())

@property
def descripcion(self) -> str:
        return self._descripcion

@descripcion.setter
def descripcion(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La descripción del producto no puede estar vacía.")
        self._descripcion = valor.strip()

@property
def disponible(self) -> bool:
        return self._disponible

@property
def stock(self)-> int:
        return self._stock
@stock.setter
def stock(self, valor: int) -> None:
        try:
            stock = int(valor)
        except (TypeError, ValueError):
            raise ValueError ("El stock debe ser un numero entero.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        self._stock = stock

@property
def estado(self)-> str:
        if self.es_de_venta():
            return f"Stock:{self.stock}"
        if self._disponible:
           return "No disponible"
        return "Pedido"

def es_de_pedido(self)-> bool:
        return self.tipo == self.TIPO_PEDIDO

def es_de_venta(self) -> bool:
        return self.tipo == self.TIPO_VENTA

def pedir(self) -> bool:
        if not self.es_de_pedido() or not self._disponible:
            return False
        self._disponible = False
        return True

def devolver(self)-> bool: 
        if not self.es_de_pedido() or self._disponible:
            return False
        self._disponible = True
        return True

def vender(self, cantidad: int = 1) -> bool:
        if not self.es_de_venta():
            return False
        if cantidad <= 0 or self.stock < cantidad:
            return False
        self.stock -= cantidad
        return True
    
    
def convertir_a_diccionario(self) -> dict:
        return {
            "nombre": self.nombre,
            "precio": self.precio,
            "descripcion": self.descripcion,
            "disponible": self.disponible,
            "stock": self.stock,
        }

def __str__(self) -> str:
        return (
            f"Nombre: {self.nombre} | Precio: {self.precio} | "
            f"Descripción: {self.descripcion} | Estado: {self.estado}"
        )