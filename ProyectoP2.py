#Programa de una tienda 
#MENU PRINCIPAL
op=1
productos=[]
while op!=6:
    print("1.registrar los productos")
    print("2.ver todos los productos")
    print("3.buscar producto")
    print("4.modificar producto")
    print("5.eliminar producto")
    print("6.salir")
    op=int(input("ingresa una opcion:")) 
    if(op==1):
        print("registrandooo...")
    elif(op==2):
        print("viendooo...")
    elif(op==3):
        print("buscandooo...")
    elif(op==4):
        print("modificandooo...")
    elif(op==5):
        print("eliminandooo...")
    else:
        print("saliendo.")
    #AGREGAR REGISTROS
if(op==1):
    nombre=input("Nombre del producto:")
    precio=input("precio:")
    cantidad=input("cantidad:")
    producto={"nombre":nombre, "precio":precio,"cantidad":cantidad}
    productos.append(producto)
    print("producto registrado")
 #CONSULTAR REGISTROS
elif(op==2):
    for producto in productos:
        print("nombre",producto["nombre"])
        print("precio",producto["precio"])
        print("cantidad",producto["cantidad"])
        print("total de productos:",len(productos))
#BUSCAR REGISTROS
elif(op==3):
     nombre=input("¿que producto buscas?")
     productoEncontrado={}
     for producto in productos:
         if producto ["nombre"]==nombre:
             print(producto)
#MODIFICAR REGISTROS
elif(op==4):
    nombre=input("¿que producto quieres modificar?")
    for producto in productos:
        if producto["nombre"]==nombre:
            producto["precio"]=input("nuevo precio:")
            producto["cantidad"]=input("nueva cantidad")
            print("modificado exitosamente!")
#ELIMINAR REGISTROS 
elif(op==5):
    nombre=input("¿que producto quieres eliminar?")
    productosEliminar=[]
    for producto in productos:
        if producto["nombre"]==nombre:
            productosEliminar.append(producto)
    for producto in productosEliminar:
        productos.remove(producto)
        print("producto eliminado")
elif(op==6):
    print("saliendo")
else:
    print("error")
     