import random

def generar_palabra():
    palabra = ""
    for i in range(4):
        letra = chr(random.randint(97, 122))  # letras de 'a' a 'z'
        palabra = palabra + letra
    return palabra


def generar_matriz(n):
    matriz = []
    for i in range(n):
        fila = ["" for x in range(n)]
        for j in range(n):
            fila[j] = generar_palabra()
        matriz = matriz + [fila]
    return matriz


def tiene_vocal(palabra):
    for letra in palabra:
        if letra in "aeiou":
            return True
    return False


def mostrar_matriz(matriz):
    for fila in matriz:
        for palabra in fila:
            if tiene_vocal(palabra):
                print(palabra.upper(), end="  ")  # en mayúscula si tiene vocal
            else:
                print(palabra, end="  ")  # normal si no tiene vocal
        print()


# --- Algoritmo Divide y Vencerás ---
def contar_vocales_matriz(matriz):
    n = len(matriz)
    if n == 1:
        if tiene_vocal(matriz[0][0]):
            return 1
        else:
            return 0

    mitad = n // 2
    sub1 = [fila[:mitad] for fila in matriz[:mitad]]
    sub2 = [fila[mitad:] for fila in matriz[:mitad]]
    sub3 = [fila[:mitad] for fila in matriz[mitad:]]
    sub4 = [fila[mitad:] for fila in matriz[mitad:]]

    total = (contar_vocales_matriz(sub1) +
             contar_vocales_matriz(sub2) +
             contar_vocales_matriz(sub3) +
             contar_vocales_matriz(sub4))
    return total


# --- Programa principal ---
print("PROGRAMA: MATRIZ DE PALABRAS Y DETECTOR DE VOCALES\n")
tamaño = int(input("Ingrese el tamaño de la matriz cuadrada: "))

matriz = generar_matriz(tamaño)
print("\nMatriz generada (las palabras con vocal están en MAYÚSCULAS):\n")
mostrar_matriz(matriz)

resultado = contar_vocales_matriz(matriz)
print("\nCantidad de palabras que tienen al menos una vocal:", resultado)