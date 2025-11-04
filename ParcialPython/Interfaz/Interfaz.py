from controlador.AnimalControlador import (
    listarAnimales, crearAnimal, consultarAnimal, actualizarAnimal, eliminarAnimal
)
from controlador.produccionControlador import (
    registrarProduccion, actualizarProduccion, eliminarRegistroProduccion,
    consultarProduccionSemanal, consultarProduccionAcumulada, listarProduccionDeAnimal
)

class Interfaz:
    def __init__(self, db, AnimalClase):
        self.db = db
        self.AnimalClase = AnimalClase


    def imprimirResultado(self, res):
        if res["estado"] == "ok":
            print(res["mensaje"])
            if res["datos"] != []:
                i = 0
                for fila in res["datos"]:
                    print(str(i) + ": " + str(fila))
                    i += 1
        else:
            print(res["mensaje"])


    def menuPrincipal(self):
        print("\n=== SISTEMA GRANJA AVÍCOLA ===")
        print("1) Menú Animales (CRUD)")
        print("2) Menú Producción (CRUD)")
        print("0) Salir")
        op = input("Opción: ").strip()
        return op

    def menuAnimales(self):
        print("\n--- MENÚ ANIMALES ---")
        print("1) Listar animales")
        print("2) Consultar animal por código")
        print("3) Crear animal")
        print("4) Actualizar animal")
        print("5) Eliminar animal")
        print("6) Volver")
        op = input("Opción: ").strip()

        match op:
            case "1":
                r = listarAnimales(self.db)
                self.imprimirResultado(r)
            case "2":
                codigo = input("Código: ").strip().upper()
                r = consultarAnimal(self.db, codigo)
                self.imprimirResultado(r)
            case "3":
                codigo = input("Código nuevo: ").strip().upper()
                raza = input("Raza: ").strip()
                edadTxt = input("Edad (número): ").strip()
                if edadTxt.isdigit():
                    edad = int(edadTxt)
                    r = crearAnimal(self.db, self.AnimalClase, codigo, raza, edad)
                else:
                    r = {"estado": "error", "mensaje": "Edad inválida", "datos": []}
                self.imprimirResultado(r)
            case "4":
                codigo = input("Código a actualizar: ").strip().upper()
                nuevaRaza = input("Nueva raza: ").strip()
                edadTxt = input("Nueva edad (número): ").strip()
                if edadTxt.isdigit():
                    nuevaEdad = int(edadTxt)
                    r = actualizarAnimal(self.db, codigo, nuevaRaza, nuevaEdad)
                else:
                    r = {"estado": "error", "mensaje": "Edad inválida", "datos": []}
                self.imprimirResultado(r)
            case "5":
                codigo = input("Código a eliminar: ").strip().upper()
                r = eliminarAnimal(self.db, codigo)
                self.imprimirResultado(r)
            case "6":
                return
            case _:
                print("Opción no válida")

    def menuProduccion(self):
        print("\n--- MENÚ PRODUCCIÓN ---")
        print("1) Registrar producción (por periodo)")
        print("2) Actualizar producción (por periodo)")
        print("3) Eliminar registro (por periodo)")
        print("4) }Listar producción completa de un animal -> (recomendado antes de consultar lo demás)")
        print("5) Consultar producción acumulada de un animal")
        print("6) Consultar producción de un periodo")
        print("7) Volver")
        op = input("Opción: ").strip()

        match op:
            case "1":
                codigo = input("Código animal: ").strip().upper()
                periodo = input("Periodo (ej: MAY1, AGOS3): ").strip().upper()
                cantTxt = input("Cantidad de huevos: ").strip()
                if cantTxt.isdigit():
                    cant = int(cantTxt)
                    r = registrarProduccion(self.db, codigo, periodo, cant)
                else:
                    r = {"estado": "error", "mensaje": "Cantidad inválida", "datos": []}
                self.imprimirResultado(r)
            case "2":
                codigo = input("Código animal: ").strip().upper()
                periodo = input("Periodo a actualizar (ej: MAY1, AGOS3): ").strip().upper()
                cantTxt = input("Nueva cantidad: ").strip()
                if cantTxt.isdigit():
                    cant = int(cantTxt)
                    r = actualizarProduccion(self.db, codigo, periodo, cant)
                else:
                    r = {"estado": "error", "mensaje": "Cantidad inválida", "datos": []}
                self.imprimirResultado(r)
            case "3":
                codigo = input("Código animal: ").strip().upper()
                periodo = input("Periodo a eliminar (ej: MAY1, AGOS3): ").strip().upper()
                r = eliminarRegistroProduccion(self.db, codigo, periodo)
                self.imprimirResultado(r)
            case "4":
                codigo = input("Código animal: ").strip().upper()
                r = listarProduccionDeAnimal(self.db, codigo)
                self.imprimirResultado(r)
            case "5":
                codigo = input("Código animal: ").strip().upper()
                r = consultarProduccionAcumulada(self.db, codigo)
                self.imprimirResultado(r)
            case "6":
                codigo = input("Código animal: ").strip().upper()
                periodo = input("Periodo (ej: MAY1, AGOS3): ").strip().upper()
                r = consultarProduccionSemanal(self.db, codigo, periodo)
                self.imprimirResultado(r)
            case "7":
                return
            case _:
                print("Opción no válida")

  
    def Iniciar(self):
        while True:
            op = self.menuPrincipal()
            match op:
                case "1":
                    self.menuAnimales()
                case "2":
                    self.menuProduccion()
                case "0":
                    print("Programa finalizado.")
                    break
                case _:
                    print("Opción no válida")
