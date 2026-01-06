class Producto:
    def __init__(self,nombre,precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def mostrar_producto(self):
        print('Nombre: ',self.nombre)
