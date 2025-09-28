import datetime

class Libro:
    def __init__(self, id_libro, titulo_libro, autor_libro):
        self.id_libro = id_libro
        self.titulo = titulo_libro
        self.autor = autor_libro
    
    def __str__(self):
        return f"ID: {self.id_libro}   Título: {self.titulo}   Autor: {self.autor}"

class Estudiante:
    def __init__ (self, id_estudiante, nombres_estudiante, apellidos_estudiante):
        self.id_estudiante = id_estudiante
        self.nombres = nombres_estudiante
        self.apellidos = apellidos_estudiante

    def __str__(self):
        return f"ID: {self.id_estudiante}   Nombres: {self.nombres}   Apellidos: {self.apellidos}"

class Prestamo:
    def __init__ (self, libro, estudiante, fecha_prestamo):
        self.libro = libro
        self.estudiante = estudiante
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion = None

    def __str__(self):
        estado = self.fecha_devolucion if self.fecha_devolucion else "Pendiente de devolución"
        return (f"    Préstamo    \n"
                f"Libro: {self.libro.titulo}\n"
                f"Estudiante: {self.estudiante.nombres} {self.estudiante.apellidos}\n"
                f"Fecha de préstamo: {self.fecha_prestamo}\n"
                f"Fecha de devolución: {estado}\n"
                f"              ")
    
class Biblioteca:
    def __init__ (self):
        self.libros = {}
        self.estudiantes = {}
        self.prestamos_activos = {}
        self.historial_prestamos = []
    
    def agregar_libro(self, libro):
        self.libros[libro.id_libro] = libro
    
    def agregar_estudiante(self, estudiante):
        self.estudiantes[estudiante.id_estudiante] = estudiante
    
    def buscar_libro(self, id_libro):
        return self.libros.get(id_libro)
    
    def buscar_estudiante(self, id_estudiante):
        return self.estudiantes.get(id_estudiante)

    def realizar_prestamo(self, id_libro, id_estudiante):
        libro_prestamo = self.buscar_libro(id_libro)
        estudiante_prestamo = self.buscar_estudiante(id_estudiante)

        if not libro_prestamo or not estudiante_prestamo:
            print("\nError: El ID del libro o del estudiante no existe.")
            return
        
        if id_libro in self.prestamos_activos:
            print(f"\nError: El libro '{libro_prestamo.titulo}' ya se encuentra prestado.")
            return
        
        fecha_prestamo = datetime.date.today().strftime("%Y %m %d")
        nuevo_prestamo = Prestamo(libro_prestamo, estudiante_prestamo, fecha_prestamo)
        
        self.prestamos_activos[id_libro] = nuevo_prestamo
        self.historial_prestamos.append(nuevo_prestamo)
        
        print("\n   Préstamo realizado con éxito   ")
        print(f"Libro: {libro_prestamo.titulo}")
        print(f"Estudiante: {estudiante_prestamo.nombres} {estudiante_prestamo.apellidos}")
        print(f"Fecha: {fecha_prestamo}")
    
    def registrar_devolucion(self, id_libro):
        if id_libro not in self.prestamos_activos:
            print(f"\nError: No se encontró un préstamo activo para el libro con ID {id_libro}.")
            return
        
        prestamo_a_devolver = self.prestamos_activos[id_libro]
        fecha_devolucion = datetime.date.today().strftime("%Y %m %d")
        prestamo_a_devolver.fecha_devolucion = fecha_devolucion
        
        del self.prestamos_activos[id_libro]

        print("\n   Devolución registrada con éxito   ")
        print(f"Libro: '{prestamo_a_devolver.libro.titulo}'")
        print(f"Fecha de devolución: {fecha_devolucion}")

    def mostrar_libros(self):
        print("\n    Catálogo de Libros    ")
        if not self.libros:
            print("No hay libros registrados.")
            return
        for libro in self.libros.values():
            print(libro)

    def mostrar_estudiantes(self):
        print("\n    Lista de Estudiantes    ")
        if not self.estudiantes:
            print("No hay estudiantes registrados.")
            return
        for estudiante in self.estudiantes.values():
            print(estudiante)

    def mostrar_historial_prestamos(self):
        print("\n    Historial de Préstamos    ")
        if not self.historial_prestamos:
            print("No hay préstamos registrados.")
            return
        for prestamo in self.historial_prestamos:
            print(prestamo)

def main():
    biblioteca = Biblioteca()
    
    biblioteca.agregar_libro(Libro("L001", "Don Quijote de la Mancha", "Miguel de Cervantes Saavedra"))
    biblioteca.agregar_libro(Libro("L002", "Historia de dos ciudades", "Charles Dickens"))
    biblioteca.agregar_libro(Libro("L003", "El Señor de los Anillos", "J.R.R. Tolkien"))
    biblioteca.agregar_libro(Libro("L004", "El Principito", "Antoine de Saint Exupéry"))
    biblioteca.agregar_libro(Libro("L005", "Harry Potter y la piedra filosofal", "J.K. Rowling"))

    biblioteca.agregar_estudiante(Estudiante("1092534548", "Gylmar", "Rodriguez"))
    biblioteca.agregar_estudiante(Estudiante("1033097809", "Alejandro", "Olaya"))
    
    while True:
        print("\n      Menú Biblioteca     ")
        print("1. Realizar Préstamo")
        print("2. Registrar Devolución")
        print("3. Mostrar Libros")
        print("4. Mostrar Estudiantes")
        print("5. Ver Historial de Préstamos")
        print("6. Registrar Nuevo Estudiante")
        print("0. Salir")
        
        opcion = input("Ingrese una opción: ")

        if opcion == "1":
            print("\n   Nuevo Préstamo   ")
            id_libro = input("Introduce el ID del libro (ej. L001): ")
            id_estudiante = input("Introduce el ID del estudiante (ej. E001): ")
            biblioteca.realizar_prestamo(id_libro, id_estudiante)

        elif opcion == "2":
            print("\n   Registrar Devolución   ")
            id_libro_devuelto = input("Ingrese el ID del libro a devolver: ")
            biblioteca.registrar_devolucion(id_libro_devuelto)
        
        elif opcion == "3":
            biblioteca.mostrar_libros()
        
        elif opcion == "4":
            biblioteca.mostrar_estudiantes()

        elif opcion == "5":
            biblioteca.mostrar_historial_prestamos()
        
        elif opcion == "6":
            print("\n   Registro de Nuevo Estudiante   ")
            id_nuevo = input("Ingrese el nuevo ID del estudiante: ")
            nombres_nuevos = input("Ingrese los nombres del estudiante: ")
            apellidos_nuevos = input("Ingrese los apellidos del estudiante: ")

            if biblioteca.buscar_estudiante(id_nuevo):
                print("\nError: Ya existe un estudiante con ese ID.")
            else:
                nuevo_estudiante = Estudiante(id_nuevo, nombres_nuevos, apellidos_nuevos)
                biblioteca.agregar_estudiante(nuevo_estudiante)
                print(f"\n   Estudiante '{nombres_nuevos} {apellidos_nuevos}' registrado con éxito.")
        
        elif opcion == "0":
            print("\nSaliendo del programa")
            break
        
        else:
            print("\nOpción no válida, intente de nuevo. ")

if __name__ == "__main__":
    main()