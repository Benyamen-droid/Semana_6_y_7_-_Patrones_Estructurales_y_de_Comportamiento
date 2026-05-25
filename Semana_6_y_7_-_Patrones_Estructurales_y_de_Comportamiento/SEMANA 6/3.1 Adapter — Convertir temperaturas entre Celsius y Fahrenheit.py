class TermometroFahrenheit:
    def __init__(self, grados):
        self.grados = grados
        
    def leer_temperatura(self):
        return f'{self.grados} °F'


class AdaptadorCelsius:
    def __init__(self, termometro_f):
        self.termometro_f = termometro_f
        
    def leer_temperatura(self):
        celsius = (self.termometro_f.grados - 32) * 5 / 9
        return f'{celsius:.2f} °C (desde {self.termometro_f.grados} °F)'


# Uso
t = TermometroFahrenheit(98.6)
adaptado = AdaptadorCelsius(t)
print(t.leer_temperatura())
print(adaptado.leer_temperatura())