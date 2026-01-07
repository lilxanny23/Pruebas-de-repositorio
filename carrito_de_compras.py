# Creo un docuemnto donde voy a probar el carrito de compras

class Carrito:
    def __init__(self, productos):
        self.productos = productos

    def visualizar_carrito(self):
        print(self.productos)

carrito_usuario = Carrito([ ])

while True:
    carrito_usuario.visualizar_carrito()
<<<<<<< HEAD
    input('Presione ENTER para salir')
=======
    input('Press enter to continue...')
>>>>>>> pruebas
    break