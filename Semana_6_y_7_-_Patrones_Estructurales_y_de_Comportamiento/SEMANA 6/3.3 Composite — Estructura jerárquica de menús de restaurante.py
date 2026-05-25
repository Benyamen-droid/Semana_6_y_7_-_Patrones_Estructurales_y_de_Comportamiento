class ElementoMenu:
    def __init__(self, nombre):
        self.nombre = nombre
        
    def mostrar(self, nivel=0):
        pass


class Plato(ElementoMenu):
    def __init__(self, nombre, precio):
        super().__init__(nombre)
        self.precio = precio
        
    def mostrar(self, nivel=0):
        print(' ' * nivel + f'- {self.nombre}: S/ {self.precio:.2f}')


class CategoriaMenu(ElementoMenu):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.items = []
        
    def agregar(self, elemento):
        self.items.append(elemento)
        
    def mostrar(self, nivel=0):
        print(' ' * nivel + f'[{self.nombre}]')
        for item in self.items:
            item.mostrar(nivel + 2)


# Uso
menu = CategoriaMenu('Carta del Restaurante')

entradas = CategoriaMenu('Entradas')
entradas.agregar(Plato('Ceviche', 25.00))
entradas.agregar(Plato('Causa rellena', 18.00))

fondos = CategoriaMenu('Fondos')
fondos.agregar(Plato('Lomo saltado', 35.00))
fondos.agregar(Plato('Ají de gallina', 28.00))

bebidas = CategoriaMenu('Bebidas')
bebidas.agregar(Plato('Chicha morada', 8.00))
bebidas.agregar(Plato('Inca Kola', 6.00))

menu.agregar(entradas)
menu.agregar(fondos)
menu.agregar(bebidas)

menu.mostrar()
