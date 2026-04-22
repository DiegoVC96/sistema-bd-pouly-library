class Inventario:
    def __init__(self):
        self.lista_de_libros = []

    def agregar_libros(self, libro):
        self.lista_de_libros.append(libro)

    def actualizar_inventario(self, libro, cantidad):
        for lib in self.lista_de_libros:
            if lib.nombre == libro.nombre:
                lib.actualizar_cantidad(cantidad)

    def generar_alerta(self, umbral_minimo):
        alertas = [lib.nombre for lib in self.lista_de_libros if lib.cantidad < umbral_minimo]
        return f"Libros por debajo del umbral: {', '.join(alertas)}" if alertas else "No hay ningun libro por debajo del umbral minimo"