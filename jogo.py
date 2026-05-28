import time

#Criando as 6 cartelas mágicas com base nos bits (1,2,3,4,8,16,32)

cartelas = {
    1:  [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49],
    2:  [2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50],
    4:  [4, 5, 6, 7, 12, 13, 14, 15, 20, 21, 22, 23, 28, 29, 30, 31, 36, 37, 38, 39, 44, 45, 46, 47],
    8:  [8, 9, 10, 11, 12, 13, 14, 15, 24, 25, 26, 27, 28, 29, 30, 31, 40, 41, 42, 43, 44, 45, 46, 47],
    16: [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 48, 49, 50],
    32: [32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
}

print ("===========================================================================")
print ("                          o Mágiccitus dos números (1-50)                  ")
print ("===========================================================================")
print ("Pense em um número entre 1 a 50")
print ("vou te morstrar algumas listas, só precisa me dizer")
print ("se o número está nelas ou não.")
print ("===========================================================================")

# campo onde o usuário vai digitar
input ("\npensou? presione enter para começar...")

#variável que vai somar os valores e descobrir o número final
numero_descoberto = 0

for chave_binario, numeros in cartelas.items():
    print ("\n----------------------------------------------------------")
    print ("O seu número está nessa lista?")
    print ("----------------------------------------------------------")

    for i, num in enumerate(numeros):
        print(f"{num:02d}", end="  ")
        if (i +1) % 5 == 0:
            print()  # Quebra de linha a cada 5 números
    print ("\n----------------------------------------------------------")

    resposta = input("Digite 's' para sim ou 'n' para não: ").strip().lower()

    if resposta == 's':
                numero_descoberto += chave_binario
    print ("===========================================================================")

    time.sleep(1.5)
    print ("===========================================================================")

    if numero_descoberto == 0:
            print(" Você respondeu 'não' para todas as listas")
            print(" Desse jeito não consigo ADIVINHAR!")

    elif numero_descoberto > 50:
            print("Número não existe")
    else:
            print(f" O número que você pensou é: {numero_descoberto}!")

    print ("===========================================================================")
                



