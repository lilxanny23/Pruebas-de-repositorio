from mi_usuario import Usuario


print('Bienvenido al sistema de compras')
while True:
    print('--- Menú de opciones ---')
    if Usuario == None:
        print('Opción 1: Iniciar sesión')
        print('Opción 2: Crear cuenta')
        print('0) Salir')
    elif Usuario == 1:
        print('1) Ver carrito')
        print('2) Wish list')
        print('3) Mi perfil')
        print('4) Buscar artículos')
        print('0) Salir')
    opcion = int(input('Selecciona una opción'))