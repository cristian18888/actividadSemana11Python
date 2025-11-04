class Animal:
    def __init__(self, codigo, raza, edad):
        self.codigo = codigo
        self.raza = raza
        self.edad = edad

    def comoTupla(self):
        return (self.codigo, self.raza, self.edad)

    def __repr__(self):
        return "Animal(codigo=" + self.codigo + ", raza=" + self.raza + ", edad=" + str(self.edad) + ")"
