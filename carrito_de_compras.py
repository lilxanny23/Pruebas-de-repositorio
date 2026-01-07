# Creo un docuemnto donde voy a probar el carrito de compras

class Carrito:
    def __init__(self, productos):
        self.productos = productos

    def visualizar_carrito(self):
        print(self.productos)

carrito_usuario = Carrito([ ])
