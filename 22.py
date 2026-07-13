peliculas = []

def leer_opcion():
    genero = input("ingrese el genero: ")
    
    
def busqueda_precio():
    print("--lista de peliculas--")
    for p in peliculas:
        print(f"nombre: {p['nombre']}, codigo: {p['codigo']}, disponible: {p['disponible']}")

def buscar_codigo():
    nombre = input("ingrese codigo: ")
    for p in peliculas: 
     if p['nombre'] == nombre:
        print("encontrado:", p) 
        return
    print("no se encontro ese codigo")


def agregar_pelicula():
    nombre = input("ingrese el nombre: ")
    codigo = int(input("ingrese el codigo: "))
    genero = input("ingrese genero: ")
    idioma = input("ingrese el idioma: ")
    es_3d = input("es 3D ?")
    precio = int(input("ingrese el precio: "))
    cupos = int(input("ingrese los cupos: "))
    duracion = int(input("ingrese la duracion:"))
    clasificacion = int(input("ingrese la clasificacion: "))

    nueva_pelicula = {
        "nombre": nombre,
        "codigo": codigo,
        "genero" : genero,
        "idioma" : idioma,
        "es_3d" : es_3d,
        "precio" : precio,
        "cupos": cupos,
        "duracion": duracion,
        "clasificacion": clasificacion
        
       }
    
    genero.append(nueva_pelicula)
    print(" agregado con exito")
    
def eliminar_pelicula():
    nombre = input("¿que desea eliminar?: ")
    for p in peliculas:
     if p['nombre'] == nombre:
        peliculas.remove(p)
        print("pelicula eliminada con exito")
        return
    print(" no se pudo eliminar")  
    

while True:
    print("1.cupos por genero")
    print("2.busqeda de peliculas por rango de precio")
    print("3.actualizar precio de pelicula")
    print("4.agregar pelicula")
    print("5.eliminar pelicula")
    print("6.salir")
    opcion = input("ingrese una opcion: ")

    if opcion == "1":
        leer_opcion()
    elif opcion == "2":
        busqueda_precio()
    elif opcion == "3":
        buscar_codigo()
    elif opcion == "4":
        agregar_pelicula()
    elif opcion == "5":
        eliminar_pelicula()
    elif opcion == "6":
        print("saliendo...")
        break
    else:
        print("opcion no valida")
    