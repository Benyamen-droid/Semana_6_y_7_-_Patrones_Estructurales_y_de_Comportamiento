class Luz:
    def __init__(self, habitacion):
        self.habitacion = habitacion
        self.encendida = False


class EncenderLuzCommand:
    def __init__(self, luz):
        self.luz = luz

    def ejecutar(self):
        self.luz.encendida = True
        print(f'Luz de {self.luz.habitacion} encendida.')

    def deshacer(self):
        self.luz.encendida = False
        print(f'Luz de {self.luz.habitacion} apagada (undo).')


class Ventilador:
    def __init__(self):
        self.velocidad = 0


class SubirVentiladorCommand:
    def __init__(self, ventilador, incremento):
        self.ventilador = ventilador
        self.incremento = incremento

    def ejecutar(self):
        self.ventilador.velocidad += self.incremento
        print(f'Ventilador a velocidad {self.ventilador.velocidad}.')

    def deshacer(self):
        self.ventilador.velocidad -= self.incremento
        print(f'Ventilador de vuelta a {self.ventilador.velocidad} (undo).')


class ControladorHogar:
    def __init__(self):
        self.historial = []

    def ejecutar(self, comando):
        comando.ejecutar()
        self.historial.append(comando)

    def deshacer(self):
        if self.historial:
            self.historial.pop().deshacer()


# Uso
luz = Luz('dormitorio')
ventilador = Ventilador()
ctrl = ControladorHogar()

ctrl.ejecutar(EncenderLuzCommand(luz))
ctrl.ejecutar(SubirVentiladorCommand(ventilador, 2))
ctrl.ejecutar(SubirVentiladorCommand(ventilador, 3))
ctrl.deshacer()  # undo velocidad
ctrl.deshacer()  # undo ventilador inicial
