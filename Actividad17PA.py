class Inventory:
    def __init__(self):
        self.products = []
    def add(self, product):
        if product and product not in self.products:
            self.products.append(product)
            print(f"{product} ha sido agregado con exito")
        else:
            print('ERROR. Producto vacio o producto ya existente')
    def delete(self, product):
        try:
            self.products.remove(product)
            print(f"{product} ha sifo eliminado con exito")
        except ValueError:
            print("ERROR. Producto no encontrado.")
    def search(self, product):
        if product in self.products:
            print(f"{product} esta en la posicion {self.products.index(product) + 1}")
        else:
            print(f"{product} no existe")

