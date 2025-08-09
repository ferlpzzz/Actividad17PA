class Inventory:
    def __init__(self):
        self.products = []
    def add(self, product):
        product = product.strip()
        if product and product not in self.products:
            self.products.append(product)
            print(f"{product} ha sido agregado con exito")
        else:
            print('ERROR. Producto vacio o producto ya existente')
    def delete(self, product):
        product = product.strip()
        try:
            self.products.remove(product)
            print(f"{product} ha sido eliminado con exito")
        except ValueError:
            print("ERROR. Producto no encontrado.")
    def search(self, product):
        product = product.strip()
        if product in self.products:
            print(f"{product} esta en la posicion {self.products.index(product) + 1}")
        else:
            print(f"{product} no existe")
    def sort(self):
        self.products.sort()
        print("El inventario ha sido ordenado alfabeticamente")
        print(self.products)
    def catalogue(self):
        for i, p in enumerate(self.products,1):
            print(f'{i}. {p}')
    def inverse(self):
        self.products.reverse()
        print("El orden de los productos en el inventario ha sido invertido")
        print(self.products)
    def count(self, product):
        product.strip()
        print(f'{product} aparece {self.products.count(product)} veces')
inventory = Inventory()
while True:
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Buscar producto")
    print("4. Ordenar inventario")
    print("5. Enlistar productos")
    print("6. Invertir orden")
    print("7. Contar producto")
    print("0. Salir")
    option = input("Opcion: ")
    match option:
        case "1":
            inventory.add(input("Producto: ").lower())
        case "2":
            inventory.delete(input("Producto a eliminar: ").lower())
        case "3":
            inventory.search(input("Producto a buscar: ").lower())
        case "4":
            inventory.sort()
        case "5":
            inventory.catalogue()
        case "6":
            inventory.inverse()
        case "7":
            inventory.count(input("Producto a contar: ").lower())
        case "0":
            print("Saliendo...")
            break
        case _:
            print("Opción inválida.")
