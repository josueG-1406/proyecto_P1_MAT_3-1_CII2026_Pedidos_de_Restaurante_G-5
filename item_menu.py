# PROYECTO FINAL POO - GRUPO 5
# Integrantes:
# Josue Sebastian Gaybor Solis
# Alex Andres Litado Leon
# Lady Stepahnia Tapia Aguirre
# Maria del Pilar Villavicencio Zambrano

class ItemMenu:
    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        self.precio = precio

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        if not nuevo_nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = nuevo_nombre

    @property
    def precio(self):
        return self.__precio

    @precio.setter
    def precio(self, nuevo_precio: float):
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.__precio = nuevo_precio

    def preparacion(self):
        return f"Preparando {self.__nombre}."

    def mostrar_informacion(self):
        return (
            f"Producto: {self.__nombre}\n"
            f"Precio: ${self.__precio:.2f}\n"
            f"Preparación: {self.preparacion()}"
        )