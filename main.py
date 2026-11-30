# PROYECTO FINAL POO - GRUPO 5
# Integrantes:
# Josue Sebastian Gaybor Solis
# Alex Andres Litado Leon
# Lady Stepahnia Tapia Aguirre
# Maria del Pilar Villavicencio Zambrano
# PRUEBA

from item_menu import ItemMenu
from plato_principal import PlatoPrincipal
from postre import Postre
from entrada import Entrada

producto = ItemMenu(nombre='Ensalada César', precio=8.50)

print('=== PRUEBA DE LA CLASE BASE ===')
print(producto.mostrar_informacion())

print('\nNombre:', producto.nombre)
print('Precio:', producto.precio)

producto.precio = 9.00
producto.nombre = 'Ensalada César Especial'

print("\nPrecio actualizado:", producto.precio)
print("Nombre actualizado:", producto.nombre)

#CREACION DE OBJETOS
plato = PlatoPrincipal ("Lomo saltado", 12.50, "Papas fritas y arroz")
postres = Postre ("Mousse de maracuyá", 4.00, es_vegano = False)
entrada1 = Entrada("Ensalada César", 4.50, True)

#PRUEBA DE LAS SUBCLASES
print (f"{plato.nombre} con {plato.guarnicion}: ${plato.precio}")
print (f"{postres.nombre} (Vegano: {postres.es_vegano}): ${postres.precio}")
print(entrada1.mostrar_informacion())

#PRUEBA DE POLIMORFISMO
print('=== PRUEBA DE POLIMORFISMO ===')
productos = [plato, postres, entrada1]

for producto in productos:
    print("\n" + producto.mostrar_informacion())