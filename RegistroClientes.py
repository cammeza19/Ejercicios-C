class Cliente:
    def __init__(self, nombre, apellido, direccion):
        self.nombre = nombre
        self.apellido = apellido
        self.direccion = direccion

    def mostrar_info(self):
        return f"Cliente: {self.nombre} {self.apellido}, Dirección: {self.direccion}"
    
class Tienda:
    def __init__(self):
        self.clientes = []

    def registrar_cliente(self, cliente):
        nombre = input("Ingrese el nombre del cliente: ")
        apellido = input("Ingrese el apellido del cliente: ")
        direccion = input("Ingrese la dirección del cliente: ")
        cliente = Cliente(nombre, apellido, direccion)
        self.clientes.append(cliente)
        print("Cliente registrado exitosamente.")

    def mostrar_clientes(self):
        for cliente in self.clientes:
            print(cliente.mostrar_info())
            
class Menu:
    def __init__(self):
        self.tienda = Tienda()

    def mostrar_menu(self):
        while True:
            print("\n--- Menú de la Tienda ---")
            print("1. Registrar Cliente")
            print("2. Mostrar Clientes")
            print("3. Salir")
            opcion = input("Seleccione una opción: ")

            if opcion == '1':
                self.tienda.registrar_cliente(None)
            elif opcion == '2':
                self.tienda.mostrar_clientes()
            elif opcion == '3':
                print("Saliendo del programa.")
                break
            else:
                print("Opción no válida. Intente nuevamente.")

#zona principal
menu = Menu()
menu.mostrar_menu()
