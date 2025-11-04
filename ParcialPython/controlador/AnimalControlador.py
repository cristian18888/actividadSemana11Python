#Solamente dejé el CRUD aqui, no supe que más poner para el controlador. Lo mismo hice con produccion para la lógica 
# de la base de datos.
def listarAnimales(db):
    datos = []
    for a in db.animales:
        datos.append({"codigo": a.codigo, "raza": a.raza, "edad": a.edad})
        
    return {"estado": "ok", "mensaje": "Listado de animales:", "datos": datos}

def crearAnimal(db, AnimalClase, codigo, raza, edad):
    codigo = codigo.strip()
    if db.buscarIndiceAnimal(codigo) != -1:
        return {"estado": "error", "mensaje": "Ya existe un animal con ese código", "datos": []}
    nuevo = AnimalClase(codigo, raza.strip(), edad)
    db.animales.append(nuevo)
    db.produccionPorAnimal[codigo] = []
    return {"estado": "ok", "mensaje": "Animal creado: " + codigo, "datos": []}

def consultarAnimal(db, codigo):
    codigo = codigo.strip()
    i = db.buscarIndiceAnimal(codigo)
    if i == -1:
        return {"estado": "error", "mensaje": "Animal no encontrado", "datos": []}
    a = db.animales[i]
    datos = [{"codigo": a.codigo, "raza": a.raza, "edad": a.edad}]
    return {"estado": "ok", "mensaje": "Animal encontrado:", "datos": datos}

def actualizarAnimal(db, codigo, nuevaRaza, nuevaEdad):
    codigo = codigo.strip()
    i = db.buscarIndiceAnimal(codigo)
    if i == -1:
        return {"estado": "error", "mensaje": "Animal no encontrado", "datos": []}
    a = db.animales[i]
    a.raza = nuevaRaza.strip()
    a.edad = nuevaEdad
    return {"estado": "ok", "mensaje": "Animal actualizado: " + codigo, "datos": []}

def eliminarAnimal(db, codigo):
    codigo = codigo.strip()
    i = db.buscarIndiceAnimal(codigo)
    if i == -1:
        return {"estado": "error", "mensaje": "Animal no encontrado", "datos": []}
    eliminado = db.animales.pop(i)
    if codigo in db.produccionPorAnimal:
        del db.produccionPorAnimal[codigo]
    return {"estado": "ok", "mensaje": "Animal eliminado: " + eliminado.codigo, "datos": []}
