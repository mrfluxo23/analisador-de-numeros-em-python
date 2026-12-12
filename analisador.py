pares = 0
impar = 0
soma = 0
maior = 0
menor = 101

for i in range(10):
    num = int(input("DIGiTE UM NUMERO:  "))
    while num < 1 or num > 100:
        print("numero invalido")
        num = int(input("DIGITE UM NUMERO:  "))

    soma += num
    if num > maior:
        maior = num
    if num < menor:
        menor = num
    if num % 2 == 0:
        print("Esse numero é par")
        pares += 1

    else:
        print("Esse número é impar")
        impar += 1


media = soma / 10
print("========== RELATÓRIO FINAL ==========")
print(f"Quantidade de números pares: {pares}")
print(f"Quantidade de números ímpares: {impar}")
print(f"Soma total: {soma}")
print(f"Média dos números: {media}")
print(f"Maior número digitado: {maior}")
print(f"Menor número digitado: {menor}")
print("====================================")
print("Programa finalizado!")