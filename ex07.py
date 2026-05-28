def contar_digitos(numero):
    contador = 0

    while numero > 0:
        numero = numero // 10
        contador += 1

    return contador

print(contar_digitos(12345))