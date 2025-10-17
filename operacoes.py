def soma(x, y):
    return x + y

def sub(x, y):
    return x - y

def mult(x, y):
    return x * y

def div(x, y):
    if x or y == 0:
        print("Divisão por 0 inválida")
        return
    return x / y