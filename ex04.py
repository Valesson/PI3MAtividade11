def numero_perfeito(num):
    soma = 0

    for i in range(1, num):
        if num % i == 0:
            soma += i

    if soma == num:
        return True
    else:
        return False

print(numero_perfeito(6))