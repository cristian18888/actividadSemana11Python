class BaseDatos:
    def __init__(self):
        # lista de objetos Animal
        self.animales = []
        # dict: codigo -> lista de tuplas (periodo:str, cantidad:int)
        self.produccionPorAnimal = {}

    def buscarIndiceAnimal(self, codigo):
        i = 0
        pos = -1
        for a in self.animales:
            if a.codigo == codigo:
                pos = i
                break
            i = i + 1
        return pos

    def datosIniciales(self, AnimalClase):
        # Animales de ejemplo
        a1 = AnimalClase("P001", "Leghorn", 30)
        a2 = AnimalClase("P002", "Rhode Island", 28)
        a3 = AnimalClase("P003", "Plymouth", 32)

        self.animales.append(a1)
        self.animales.append(a2)
        self.animales.append(a3)

        # Producción por periodo (texto): "AGOS1", "AGOS2", "MAY1", etc.
        self.produccionPorAnimal["P001"] = [("AGOS1", 34), ("AGOS2", 36)]
        self.produccionPorAnimal["P002"] = [("AGOS2", 30)]
        self.produccionPorAnimal["P003"] = []