
# Programa: Gestión básica de libros
# Asignatura: Programación Orientada a Objetos

# Definición de la clase Libro
class Libro:

    # Constructor de la clase
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self._disponible = True

    # Método para prestar un libro
    def prestar(self):
        if self._disponible:
            self._disponible = False
            print(f"El libro '{self.titulo}' ha sido prestado.")
        else:
            print(f"El libro '{self.titulo}' no está disponible.")

    # Método para devolver un libro
    def devolver(self):
        if not self._disponible:
            self._disponible = True
            print(f"El libro '{self.titulo}' ha sido devuelto.")
        else:
            print(f"El libro '{self.titulo}' ya se encuentra disponible.")

    # Método para mostrar la información del libro
    def mostrar_informacion(self):
        print("\n--- Información del libro ---")
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Número de páginas: {self.paginas}")
        print(f"Disponibilidad: {'Disponible' if self._disponible else 'Prestado'}")


# Creación de dos objetos de la clase Libro
libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 417)
libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)

# Mostrar información de los libros
print("SISTEMA DE GESTIÓN DE BIBLIOTECA")

libro1.mostrar_informacion()
libro2.mostrar_informacion()

# Utilización de los métodos
print("\n--- Préstamo de libros ---")
libro1.prestar()
libro2.prestar()

# Mostrar disponibilidad después del préstamo
print("\n--- Estado actual de los libros ---")
libro1.mostrar_informacion()
libro2.mostrar_informacion()

# Devolver un libro
print("\n--- Devolución de libros ---")
libro1.devolver()

# Mostrar información final
print("\n--- Estado final ---")
libro1.mostrar_informacion()
libro2.mostrar_informacion()
