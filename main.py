from classes.inventario import Inventario
from classes.libros import Libro
from classes.prestamos import Prestamo
from classes.usuarios import Usuario


def registrar_libro():
    nombre = input("Nombre del libro: ")
    categoria = input("Categoria: ")
    rating = float(input("Rating: "))
    cantidad = int(input("Cantidad: "))
    libro = Libro(nombre, categoria, rating, cantidad)
    return libro

def registrar_usuario():
    nombre = input("Nombre del Usuario: ")
    direccion = input("Direccion del Usuario: ")
    telefono = input("Telefono del Usuario: ")
    usuario = Usuario(nombre, direccion, telefono)
    return usuario

def registrar_prestamo(usuarios, inventario):
    nombre_usuario = input("Nombre del usuario: ")
    usuario = next((us for us in usuarios if us.nombre == nombre_usuario), None)
    if not usuario:
        print("Cliente no encontrado")
        return
    
    libros = []

    while True:
        nombre_libro = input("Nombre del libro (dejar vacio para finalizar): ")
        if not nombre_libro:
            break
        libro = next((li for li in inventario.lista_de_libros if li.nombre == nombre_libro),None)
        if libro:
            libros.append(libro)
        else:
            print("Libro no encontrado")

    if libros:
        prestamo = Prestamo(usuario, libros)
        prestamo.registrar_prestamo()
        print("El prestamo ha sido registrado con exito")
    else:
        print("No se han registrado libros para el prestamo")

def mostrar_menu():
    print("\n --- Menu de gestion de Pouly Library ---")
    print("1. Registrar Libro")
    print("2. Registrar Usuario")
    print("3. Registrar Prestamo")
    print("4. Mostrar informacion acerca de Libros")
    print("5. Mostrar informacion acerca de Usuarios")
    print("6. Generar alerta de inventario")
    print("7. Salir")

def main():
    libros = []
    usuarios = []
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            libro = registrar_libro()
            if libro:
                libros.append(libro)
                print("Libro registrado con exito")

        elif opcion == "2":
            usuario = registrar_usuario()
            if usuario:
                usuarios.append(usuario)
                print("Usuario registrado con exito")

        elif opcion == "3":
            registrar_prestamo(usuarios, inventario)

        elif opcion == "4":
            for libro in libros:
                print(libro.mostrar_informacion())
                
        elif opcion == "5":
            for usuario in usuarios:
                print(usuario.mostrar_informacion())

        elif opcion == "6":
            umbral_minimo = int(input("ingrese el umbral minimo del inventario: "))
            print(inventario.generar_alerta(umbral_minimo))

        elif opcion == "7":
            print("Saliendo del sistema ¡Gracias por usar Pouly Library APP!")
            break
        else:
            print("Opcion no valida, intente nuevamente")

if __name__== "__main__":
    main()