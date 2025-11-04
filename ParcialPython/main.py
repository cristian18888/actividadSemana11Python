from modelo.Animal import Animal
from modelo.baseDeDatos import BaseDatos
from Interfaz.Interfaz import Interfaz

def main():
    db = BaseDatos()
    db.datosIniciales(Animal)
    ui = Interfaz(db, Animal)
    ui.Iniciar()

if __name__ == "__main__":
    main()