# Clase que representa a un alumno con su nombre y calificación
class Alumno:
    def __init__(self, nombre, calificacion):
        self.nombre = nombre
        self.calificacion = calificacion


# Clase Nodo, que forma parte de la lista enlazada
class Nodo:
    def __init__(self, alumno):
        # Cada nodo guarda un objeto de tipo Alumno
        self.alumno = alumno
        # Y un puntero al siguiente nodo
        self.siguiente = None


# Función para agregar un nodo al final de la lista
def agregar_al_final(nodo_inicial, alumno):
    # Creamos un nuevo nodo con el objeto Alumno recibido
    nuevo_nodo = Nodo(alumno)
    # Si la lista está vacía, este será el primer nodo
    if nodo_inicial is None:
        nodo_inicial = nuevo_nodo
        return nodo_inicial
    # Si ya hay nodos, recorremos hasta el último
    temporal = nodo_inicial
    while temporal.siguiente:
        temporal = temporal.siguiente
    # Conectamos el último nodo con el nuevo
    temporal.siguiente = nuevo_nodo
    return nodo_inicial


# Función para agregar un nodo al inicio de la lista y para esto se crea un nuevo nodo donde se almacena la nueva info
def agregar_al_inicio(nodo_inicial, alumno):
    nuevo_nodo = Nodo(alumno)
    # Apunta el nuevo nodo hacia el que era el primero
    nuevo_nodo.siguiente = nodo_inicial
    return nuevo_nodo


# Imprime toda la lista de alumnos
def imprimir_lista(nodo):
    if nodo is None:
        print("La lista está vacía.")
        return
    while nodo:
        print(f"Alumno: {nodo.alumno.nombre}, Calificación: {nodo.alumno.calificacion}")
        nodo = nodo.siguiente


# Busca un alumno por su nombre
def buscar_por_nombre(nodo, nombre):
    while nodo:
        if nodo.alumno.nombre.lower() == nombre.lower():
            return nodo
        nodo = nodo.siguiente
    return None


# Busca todos los alumnos que tengan una calificación específica
def buscar_por_calificacion(nodo, calificacion):
    resultados = []
    while nodo:
        if float(nodo.alumno.calificacion) == float(calificacion):
            resultados.append(nodo)
        nodo = nodo.siguiente
    return resultados


# Elimina a un alumno por su nombre
def eliminar_por_nombre(nodo, nombre):
    if nodo is None:
        return None
    if nodo.alumno.nombre.lower() == nombre.lower():
        print(f"Alumno {nombre} eliminado.")
        return nodo.siguiente
    temporal = nodo
    while temporal.siguiente:
        if temporal.siguiente.alumno.nombre.lower() == nombre.lower():
            print(f"Alumno {nombre} eliminado.")
            temporal.siguiente = temporal.siguiente.siguiente
            return nodo
        temporal = temporal.siguiente
    print(f"No se encontró el alumno {nombre}.")
    return nodo
def eliminar_por_calificacion(nodo_inicial, calificacion):
    
    # Eliminar nodos del inicio que coincidan
    while nodo_inicial is not None and nodo_inicial.dato.calificacion == calificacion:
        nodo_inicial = nodo_inicial.siguiente

    # Si la lista quedó vacía, retornamos None
    if nodo_inicial is None:
        return None

    # Recorremos el resto de la lista
    temporal = nodo_inicial
    while temporal.siguiente is not None:
        if temporal.siguiente.dato.calificacion == calificacion:
            # Eliminamos el nodo siguiente
            temporal.siguiente = temporal.siguiente.siguiente
            # No avanzamos temporal aquí porque el nuevo siguiente también podría coincidir
        else:
            # Solo avanzamos si no eliminamos
            temporal = temporal.siguiente

    return nodo_inicial

# Devuelve el primer nodo (la cabeza)
def obtener_cabeza(nodo_inicial):
    return nodo_inicial


# Devuelve el último nodo (la cola)
def obtener_cola(nodo_inicial):
    temporal = nodo_inicial
    while temporal and temporal.siguiente:
        temporal = temporal.siguiente
    return temporal

def main():
    lista = None

    # Agregamos alumnos ya predefinidos
    lista = agregar_al_inicio(lista, Alumno("Pao", 98))
    lista = agregar_al_final(lista, Alumno("Chio", 90))
    lista = agregar_al_final(lista, Alumno("Luis", 85))
    lista = agregar_al_inicio(lista, Alumno("Carlos", 92))
    lista = agregar_al_final(lista, Alumno("Angel", 90))
    lista = agregar_al_final(lista, Alumno("María", 78))

    # Menú de opciones
    while True:
        print("\n--- MENÚ DE ALUMNOS ---")
        print("1. Agregar alumno")
        print("2. Mostrar lista de alumnos")
        print("3. Buscar alumno por nombre")
        print("4. Buscar alumno por calificación")
        print("5. Eliminar alumno por nombre")
        print("6. Eliminar por calificacion")
        print("7. Ver último alumno")
        print("8. Ver primer alumno")
        print("9. Agregar al inicio")
        print("10. Salir")

        opcion = input("Elige una opción: ")
#SEgun la op ingresada se llama al metodo 
        if opcion == "1":
            nombre = input("Nombre del alumno: ")
            calificacion = float(input("Calificación: "))
            lista = agregar_al_final(lista, Alumno(nombre, calificacion))
            print(f"Alumno {nombre} agregado con calificación {calificacion}.")

        elif opcion == "2":
            imprimir_lista(lista)

        elif opcion == "3":
            nombre = input("Nombre del alumno a buscar: ")
            alumno = buscar_por_nombre(lista, nombre)
            if alumno:
                print(f"Alumno encontrado: {alumno.alumno.nombre}, Calificación: {alumno.alumno.calificacion}")
            else:
                print(f"No se encontró el alumno {nombre}.")

        elif opcion == "4":
            calificacion = float(input("Calificación a buscar: "))
            encontrados = buscar_por_calificacion(lista, calificacion)
            if encontrados:
                print(f"Alumnos con calificación {calificacion}:")
                for alumno in encontrados:
                    print(f" - {alumno.alumno.nombre}")
            else:
                print(f"No hay alumnos con calificación {calificacion}.")

        elif opcion == "5":
            nombre = input("Nombre del alumno a eliminar: ")
            lista = eliminar_por_nombre(lista, nombre)
        elif opcion == "6":
            calificacion = input("Calificación a eliminar: ")
            lista = eliminar_por_calificacion(lista, calificacion)
        elif opcion == "7":
            ultimo = obtener_cola(lista)
            if ultimo:
                print(f"Último alumno: {ultimo.alumno.nombre}, Calificación: {ultimo.alumno.calificacion}")
            else:
                print("La lista está vacía.")

        elif opcion == "8":
            primero = obtener_cabeza(lista)
            if primero:
                print(f"Primer alumno: {primero.alumno.nombre}, Calificación: {primero.alumno.calificacion}")
            else:
                print("La lista está vacía.")

        elif opcion == "9":
            nombre = input("Nombre del alumno: ")
            calificacion = float(input("Calificación: "))
            lista = agregar_al_inicio(lista, Alumno(nombre, calificacion))
            print(f"Alumno {nombre} agregado con calificación {calificacion}.")

        elif opcion == "10":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida, intenta de nuevo.")

main()

