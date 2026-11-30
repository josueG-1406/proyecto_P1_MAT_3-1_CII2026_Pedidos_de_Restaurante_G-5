# PROYECTO FINAL POO - GRUPO 5
# Integrantes:
# Josue Sebastian Gaybor Solis
# Alex Andres Litado Leon
# Lady Stepahnia Tapia Aguirre
# Maria del Pilar Villavicencio Zambrano

from item_menu import ItemMenu

class PlatoPrincipal (ItemMenu):
    def __init__(self, nombre: str, precio: float , guarnicion: str):
        super ().__init__(nombre, precio)
        self.guarnicion = guarnicion

    @property
    def guarnicion(self):
        return self.__guarnicion

    @guarnicion.setter
    def guarnicion(self, nueva_guarnicion: str):
        if not nueva_guarnicion.strip():
            raise ValueError ("La guarnición no puede estar vacía.")
        self.__guarnicion = nueva_guarnicion

    #POLIMORFISMO
    def preparacion(self):
        return f"Preparar el plato principal con {self.guarnicion}."

    def mostrar_informacion(self):
        return (
            f"Plato principal: {self.nombre}\n"
            f"Precio: ${self.precio:.2f}\n"
            f"Guarnición: {self.guarnicion}\n"
            f"Preparación: {self.preparacion()}"
        )

