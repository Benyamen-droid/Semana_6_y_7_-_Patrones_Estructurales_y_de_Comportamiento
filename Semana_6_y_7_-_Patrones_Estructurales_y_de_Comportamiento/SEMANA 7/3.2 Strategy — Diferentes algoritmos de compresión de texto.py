class RLECompresor:
    def comprimir(self, texto):
        if not texto:
            return ''
        resultado, i = '', 0
        while i < len(texto):
            char = texto[i]
            count = 1
            while i + count < len(texto) and texto[i + count] == char:
                count += 1
            resultado += f'{count}{char}' if count > 1 else char
            i += count
        return resultado

class InversoCompresor:
    def comprimir(self, texto):
        return texto[::-1]


class Base64Compresor:
    def comprimir(self, texto):
        import base64
        return base64.b64encode(texto.encode()).decode()

class Compresor:
    def __init__(self, estrategia):
        self.estrategia = estrategia
        
    def ejecutar(self, texto):
        return self.estrategia.comprimir(texto)


# Uso
texto = 'aaabbbccddddee'
c = Compresor(RLECompresor())
print('RLE:     ', c.ejecutar(texto))
c.estrategia = InversoCompresor()
print('Inverso: ', c.ejecutar(texto))
c.estrategia = Base64Compresor()
print('Base64:  ', c.ejecutar(texto))
