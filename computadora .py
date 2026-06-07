class Computadora:
    def __init__(self, marca, procesador, ram):
        self.marca = marca
        self.procesador = procesador
        self.ram = ram
        self.estado = "apagada"

    def encender(self):
        if self.estado == "encendida":
            return "La computadora ya estaba prendida"
        else:
            self.estado = "encendida"
            return "Computadora encendida correctamente"

    def apagar(self):
        if self.estado == "apagada":
            return "Ya estaba apagada"
        else:
            self.estado = "apagada"
            return "Computadora apagada correctamente"

    def mostrar_informacion(self):
        return f"Marca: {self.marca} | Procesador: {self.procesador} | RAM: {self.ram} | Estado: {self.estado}"


mi_pc = Computadora("HP", "AMD Ryzen 5", "16GB")

print(mi_pc.encender())
print(mi_pc.mostrar_informacion())
print(mi_pc.encender())
print(mi_pc.apagar())
print(mi_pc.mostrar_informacion())
print(mi_pc.apagar())
