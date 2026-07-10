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

def validar_origen(origen):
    if not validar_origen.strip() !="":
        print("El origen no puede estar vacio")
        return
    
def validar_destino(destino):
    if not validar_destino.strip() !="":
        print("El destino no puede estar vacio")
        return
    
def validar_distanciaKm(Distancia):
    if not Distancia>0:
        print("La distancia debe ser mayor a 0")
        return

def validar_tipoBus(tipoBus):
    if not validar_tipoBus.strip() !="":
        return
    elif not validar_tipoBus=="normal" or validar_tipoBus=="semi-cama" or validar_tipoBus=="cama":
        return
    
def validar_servicio(servicio):
    if not validar_servicio.strip() !="":
        return
    elif not validar_servicio=="dia" or validar_tipoBus=="noche":
        return

def validar_cod(cod):
    if not validar_cod.strip() !="":
        print("El Codigo no puede estar vacio")
        return
    
def agregar_recorridos(recorrido):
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
