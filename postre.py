# PROYECTO FINAL POO - GRUPO 5
# Integrantes:
# Josue Sebastian Gaybor Solis
# Alex Andres Litado Leon
# Lady Stepahnia Tapia Aguirre
# Maria del Pilar Villavicencio Zambrano

from item_menu import ItemMenu

class Postre(ItemMenu):
    def __init__(self, nombre: str, precio: float, es_vegano: bool = False):
        super().__init__(nombre, precio)
        self.es_vegano = es_vegano

    @property
    def es_vegano(self):
        return self.__es_vegano

    @es_vegano.setter
    def es_vegano(self, valor: bool):
        self.__es_vegano = valor

    # POLIMORFISMO
    def preparacion(self):
        if self.es_vegano:
            return "Preparar y servir el postre vegano."
        else:
            return "Preparar y servir el postre tradicional."

    def mostrar_informacion(self):
        return (
            f"Postre: {self.nombre}\n"
            f"Precio: ${self.precio:.2f}\n"
            f"Vegano: {'Sí' if self.es_vegano else 'No'}\n"
            f"Preparación: {self.preparacion()}"
        )