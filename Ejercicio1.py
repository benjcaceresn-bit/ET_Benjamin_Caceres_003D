recorridos =[]
vetas =[]

def menu():
    print("""
========== MENÚ PRINCIPAL ==========
1. Asientos por ciudad de origen
2. Búsqueda de recorridos por rango de precio
3. Actualizar precio de recorrido
4. Agregar recorrido
5. Eliminar recorrido
6. Salir
=====================================
          """)
    
def leer_op(op):
    try:
        op=int(input("Ingrese la opcion que desea: "))
    except ValueError:
        print("Error: La opcion debe ser un valor numerico")
        return op
    else:
        if op>0 and op<7:
            return True
        else:
            print("La opcion debe ser entre 1 y 6")

def validar_origen():
    if not validar_origen.strip() !="":
        print("El origen no puede estar vacio")
        return
    
def validar_destino():
    if not validar_destino.strip() !="":
        print("El destino no puede estar vacio")
        return
    
def validar_distanciaKm(Distancia):
    if not Distancia>0:
        print("La distancia debe ser mayor a 0")
        return

def validar_tipoBus():
    if not validar_tipoBus.strip() !="":
        return
    elif not validar_tipoBus=="normal" or validar_tipoBus=="semi-cama" or validar_tipoBus=="cama":
        return
    
def validar_servicio():
    if not validar_servicio.strip() !="":
        return
    elif not validar_servicio=="dia" or validar_tipoBus=="noche":
        return

def validar_cod(cod):
    if not validar_cod.strip() !="":
        print("El Codigo no puede estar vacio")
        return
    
def validar_precio(precio):
    if not precio>0:
        print("El precio debe ser mayor a 0")
        return
    
def agregar_recorridos(recorrido,venta):
    cod=input("Ingrese el codigo del recorrido: ")
    validar_cod()
    origen=input("Ingrese el origen del recorrido: ").lower()
    validar_origen(origen)
    destino=input("Ingrese el destino del recorrido: ").lower()
    validar_destino(destino)
    try:
        distancia=int(input("Ingrese la cantidad de distancia a recorrer"))
    except ValueError:
        print("Error: La distancia tiene que ser un valor entero")
    else:
        validar_distanciaKm()

    tipoBus=input("Ingrese el tipo de bus normal/semi-cama/cama : ").lower()
    validar_tipoBus()

    servicio=input("Ingrese el turno del servicio dia/noche :").lower()
    validar_servicio()


    recorridos = {
        'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'día', True],
        'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
        'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'día', False],
        'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'día', True],
        'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
        'R006': ['Santiago', 'Rancagua', 90, 'normal', 'día', True],
        cod: [origen, destino, distancia, tipoBus, servicio, False]
        }
    recorrido.append(recorridos)
    print("¡Recorrido agregado con exito!")

    try:
        precio=int(input("Ingrese el precio del recorrido: "))
    except ValueError:
        print("Error: el precio debe ser un valor numerico")
    else:
        validar_precio()

    try:
        asientos=int(input("Ingrese la cantidad de asientos: "))
    except ValueError:
        print("Error: el numero de asientos debe ser un valor numerico")

    ventas = {
        'R001': [7990, 20],
        'R002': [25990, 0],
        'R003': [1990, 35],
        'R004': [12990, 8],
        'R005': [18990, 3],
        'R006': [4990, 12],
        cod: [precio, asientos]
        }
    venta.append(ventas)
    print("¡Venta del recorrido agregada con exito!")

def main():
    while True:
        menu()
        try:
            op=int(input("Ingrese la opcion que desea: "))
        except ValueError:
            print("La opcion debe ser un valor numerico")
            return op
        match op:
            case 1:
                print("===ASIENTOS POR CIUDAD===")
            case 2:
                print("===BUSQUEDA DE RECORRIDO===")
            case 3:
                print("===ACTUALIZAR PRECIO===")
            case 4:
                print("===AGREGAR RECORRIDO===")
                agregar_recorridos()
            case 5:
                print("===ELIMINAR RECORRIDO===")
            case 6:
                print("===SALIENDO DEL SISTEMA===")
                break 



main()