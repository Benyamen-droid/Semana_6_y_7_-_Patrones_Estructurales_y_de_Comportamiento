class Sensor:
    def __init__(self, nombre):
        self.nombre = nombre
        self.observadores = []
        self.temperatura = 0

    def registrar(self, obs):
        self.observadores.append(obs)

    def desregistrar(self, obs):
        self.observadores.remove(obs)

    @property
    def temperatura(self):
        return self._temperatura

    @temperatura.setter
    def temperatura(self, valor):
        self._temperatura = valor
        self._notificar()

    def _notificar(self):
        for obs in self.observadores:
            obs.actualizar(self)


class Pantalla:
    def actualizar(self, sensor):
        print(f'[Pantalla] {sensor.nombre}: {sensor.temperatura}°C')


class Alarma:
    def actualizar(self, sensor):
        if sensor.temperatura > 40:
            print(f'[ALARMA] ¡Temperatura crítica en {sensor.nombre}!')


class Logger:
    def actualizar(self, sensor):
        print(f'[LOG] temp={sensor.temperatura}°C registrada.')


# Uso
sensor = Sensor('Sala de servidores')
sensor.registrar(Pantalla())
sensor.registrar(Alarma())
sensor.registrar(Logger())

sensor.temperatura = 35
sensor.temperatura = 45