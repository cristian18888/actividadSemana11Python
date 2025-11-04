def registrarProduccion(db, codigo, periodo, cantidad):
    animal = db.buscarAnimal(codigo)
    if not animal:
        return {"estado": "error", "mensaje": "Animal no encontrado", "datos": []}
    produccion = db.buscarProduccion(codigo, periodo)
    if produccion:
        return {"estado": "error", "mensaje": f"Ya existe registro en el periodo {periodo}", "datos": []}
    db.agregarProduccion(codigo, periodo, cantidad)
    return {"estado": "ok", "mensaje": f"Producción registrada ({periodo}) para {codigo}", "datos": []}


def actualizarProduccion(db, codigo, periodo, cantidad):
    if db.actualizarProduccion(codigo, periodo, cantidad):
        return {"estado": "ok", "mensaje": f"Producción de {periodo} actualizada para {codigo}", "datos": []}
    return {"estado": "error", "mensaje": "Registro no encontrado", "datos": []}


def eliminarRegistroProduccion(db, codigo, periodo):
    if db.eliminarProduccion(codigo, periodo):
        return {"estado": "ok", "mensaje": f"Producción del periodo {periodo} eliminada", "datos": []}
    return {"estado": "error", "mensaje": "Registro no encontrado", "datos": []}


def consultarProduccionSemanal(db, codigo, periodo):
    prod = db.buscarProduccion(codigo, periodo)
    if prod:
        return {"estado": "ok", "mensaje": f"Producción del periodo {periodo}:", "datos": [prod]}
    return {"estado": "error", "mensaje": "No hay producción registrada en ese periodo", "datos": []}


def consultarProduccionAcumulada(db, codigo):
    codigo = codigo.strip()
    if codigo not in db.produccionPorAnimal:
        return {"estado": "error", "mensaje": "No hay registros para ese animal", "datos": []}
    total = 0
    for reg in db.produccionPorAnimal[codigo]:
        total = total + reg[1]
    return {"estado": "ok", "mensaje": "Producción acumulada de " + codigo + ":", "datos": [{"codigo": codigo, "total_huevos": total}]}

def listarProduccionDeAnimal(db, codigo):
    codigo = codigo.strip()
    if codigo not in db.produccionPorAnimal:
        return {"estado": "error", "mensaje": "No hay registros para ese animal", "datos": []}
    lista = db.produccionPorAnimal[codigo]
    
    datos = []
    for reg in lista:
        datos.append({"semana": reg[0], "cantidad": reg[1]})
    if datos == []:
        return {"estado": "ok", "mensaje": "Sin registros de producción para " + codigo, "datos": []}
    
    return {"estado": "ok", "mensaje": "Producción de " + codigo + ":", "datos": datos}