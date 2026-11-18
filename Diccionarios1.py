#Listas
alumnos=["Juanito","Angelito"]
#Diccionarios
alumno1={
    "nombre":"Juanito",
    "edad":15,
    "promedio":8.2
}
alumno2={
    "nombre":"Angelito",
    "edad":18,
    "promedio":10
}
#consultar valores
#forma 1
print("nombre :",alumno1["nombre"])
#forma 2
print("nombre:", alumno1.get("nombre"))
#modicar algun campo
alumno1["nombre"]="pedrito"
print("nombre:", alumno1.get("nombre"))