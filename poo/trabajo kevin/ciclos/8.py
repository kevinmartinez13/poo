class Ciclo8:
    def ejecutar(self):
        nombres = ["Ana", "Luis", "Pedro"]
        for i, nombre in enumerate(nombres, start=1):
            print(f"{i}. {nombre}")


obj8 = Ciclo8()
obj8.ejecutar()