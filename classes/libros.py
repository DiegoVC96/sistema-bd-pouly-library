class Libro:
    def __init__(self, nombre, categoria, rating, cantidad):
        self.nombre = nombre
        self.categoria = categoria
        self.rating = rating
        self.cantidad = cantidad

    def actualizar_cantidad(self, cantidad):
        self.cantidad = cantidad

    def mostrar_informacion(self):
        return f"Libro: {self.nombre}, Categoria: {self.categoria}, Rating: {self.rating}, Cantidad {self.cantidad}"