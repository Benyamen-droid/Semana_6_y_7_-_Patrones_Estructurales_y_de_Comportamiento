import time

def registrar_tiempo(func):
    def envoltura(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        fin = time.perf_counter()
        print(f'[LOG] {func.__name__} tardó {fin - inicio:.6f}s')
        return resultado
    return envoltura


@registrar_tiempo
def calcular_factorial(n):
    if n <= 1:
        return 1
    return n * calcular_factorial(n - 1)


@registrar_tiempo
def suma_lista(lista):
    return sum(lista)


# Uso
print(calcular_factorial(10))
print(suma_lista([1, 2, 3, 4, 5]))