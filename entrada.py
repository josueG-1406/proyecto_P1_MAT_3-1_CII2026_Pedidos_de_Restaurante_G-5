# PROYECTO FINAL POO - GRUPO 5
# Integrantes:
# Josue Sebastian Gaybor Solis
# Alex Andres Litado Leon
# Lady Stepahnia Tapia Aguirre
# Maria del Pilar Villavicencio Zambrano

from item_menu import ItemMenu

class Entrada(ItemMenu):
    def __init__(self, nombre: str, precio: float, fria: bool):
        super().__init__(nombre, precio)
        self.fria = fria

    @property
    def fria(self):
        return self.__fria

    @fria.setter
    def fria(self, valor: bool):
        self.__fria = valor

    # POLIMORFISMO
    def preparacion(self):
        if self.__fria:
            return "Servir fría antes del plato principal"
        else:
            return "Servir caliente antes del plato principal"

    # POLIMORFISMO
    def mostrar_informacion(self):
        return (
            f"Entrada: {self.nombre}\n"
            f"Precio: ${self.precio:.2f}\n"
            f"Preparacion: {self.preparacion()}"
        )
